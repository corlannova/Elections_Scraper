import sys
import requests
from bs4 import BeautifulSoup
import csv
from typing import List, Tuple, Optional
from bs4.element import Tag

BASE_URL = "https://www.volby.cz/pls/ps2017nss/"
DOMAIN = "www.volby.cz"

#--------------------------------------------------------------------------------
def validate_inputs() -> Tuple[str, str]:
    """Checks all the input parameters from the user. If something is wrong, the user will get an alert and the program will end."""
    # Check 1: Number of parameters (must be 3)
    if len(sys.argv) != 3:
        print("ERROR: Wrong number of parameters!")
        print("Usage: python filename.py <URL_LINK> <OUTPUT_NAME>")
        sys.exit()

    # Gets url and output file name
    url: str = sys.argv[1]
    filename: str = sys.argv[2]

    # Check 2: Correct order of parameters (url, output file name)
    if not url.startswith("http"):
        print("ERROR: First parameter must be URL, second parameter must be name of output csv file.")
        sys.exit()
    
    # Check 3: Domain check (DOMAIN)
    if DOMAIN not in url:
        print(f"ERROR: Your link must contan '{DOMAIN}'.")
        sys.exit()

    # Check 4: Correct hierarchy in web (ps32)
    if "ps311" in url:
        print("ERROR: Your link is not correct. Please provide link to the territorial unit, not to municipality.")
        sys.exit()
    
    # Check 5: Output file extension (.csv) - if it doesn't end with .csv, program will add it and not end
    if not filename.endswith(".csv"):
        filename = filename + ".csv"
    
    return url, filename
#--------------------------------------------------------------------------------
def clean_data(tag: Optional[Tag]) -> str:
    """Cleans spaces and special characters from the text."""
    if tag:
        return tag.get_text().replace('\xa0', '').replace(' ', '')
    return ""
#--------------------------------------------------------------------------------    
def get_city_details(city_url: str) -> Tuple[List[str], List[str], List[str]]:
    """Gets information about one municipality."""
    response = requests.get(city_url)
    soup = BeautifulSoup(response.text, "html.parser")

    registered: str = clean_data(soup.find("td", headers="sa2"))
    envelopes: str = clean_data(soup.find("td", headers="sa3"))
    valid: str = clean_data(soup.find("td", headers="sa6"))

    parties: List[str] = [p.get_text() for p in soup.find_all("td", class_="overflow_name")]
    votes: List[str] = [clean_data(v) for v in soup.find_all("td", class_="cislo", headers=lambda x: x and "sa2" in x and x.endswith('sb3'))]

    return [registered, envelopes, valid], parties, votes
#--------------------------------------------------------------------------------
def main() -> None:
    """Main part of the program"""
    # Checks and gets input parameters
    main_link, output_filename = validate_inputs()

    # Gets main page with list of municipalities
    print(f"Connecting to {main_link}")
    response = requests.get(main_link)
    soup = BeautifulSoup(response.text, "html.parser")
    rows = soup.find_all("tr")

    data_to_write: List[List[str]] = []
    header: List[str] = []

    # Gets list of municipalities
    for row in rows:
        code_cell = row.find("td", class_="cislo")
        name_cell = row.find("td", class_="overflow_name")

        if code_cell and code_cell.find("a") and name_cell:
            city_code = code_cell.get_text()
            city_name = row.find("td", class_="overflow_name").get_text()
            city_url = BASE_URL + code_cell.find("a")["href"]

            tech_data, party_names, votes_counts = get_city_details(city_url)

            if not header:
                header = ["code", "location", "registered", "envelopes", "valid"] + party_names

            full_row = [city_code, city_name] + tech_data + votes_counts
            data_to_write.append(full_row)
            print(f"Processed: {city_name}")

    # Writes into CSV
    with open(output_filename, mode="w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow(header)
        writer.writerows(data_to_write)

    print(f"Finished, output file {output_filename} is ready.")
#--------------------------------------------------------------------------------
if __name__ == "__main__":
    main()             