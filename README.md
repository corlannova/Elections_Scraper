# Election Scraper

This is a Python-based web scraping tool designed to extract results from the 2017 Czech Parliamentary Elections from the official [volby.cz](https://www.volby.cz/) website.

## Project Description
The program crawls the election results for a specific territorial unit (district) and saves the data into a structured CSV file. For each municipality in the selected district, the scraper extracts:
* Municipality code and name
* Number of registered voters
* Number of issued envelopes
* Number of valid votes
* Number of votes for each competing political party

## Installation
It is highly recommended to run the script within a virtual environment.

1. **Create a virtual environment:**
   `python -m venv .venv`
2. **Activate the environment (Windows):**
   `.venv\Scripts\activate`
3. **Install required libraries:**
   `pip install -r requirements.txt`

## Usage
The script requires two command-line arguments:
1. **URL:** Link to the results of the specific district (territorial unit).
2. **Output Filename:** Name of the CSV file to be created (e.g., `results_plzen.csv`).

**Example of execution:**
`python main.py "https://www.volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=2&xnumnuts=2102" "results_beroun.csv"`

## Technologies Used
* **Python 3.x**
* **Requests:** For handling HTTP requests.
* **BeautifulSoup4:** For parsing HTML content.
* **CSV:** For data storage.