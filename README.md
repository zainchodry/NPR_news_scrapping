# NPR News Scraping

## Project Description

This project is designed to scrape the latest news articles from the NPR News website. It extracts information such as the title, type, and description of articles and saves the data into CSV and Excel files for further analysis.

## Features

- Scrapes news articles from the NPR News website.
- Extracts the title, type, and description of each article.
- Saves the scraped data into `npr_news.csv` and `npr_news.xlsx` files.
- Utilizes Selenium for web scraping and BeautifulSoup for HTML parsing.

## Prerequisites

Ensure you have the following installed:

- Python 3.8 or higher
- Google Chrome browser
- ChromeDriver (compatible with your Chrome version)

## Installation

1. Clone this repository:
   ```bash
   git clone NPR_news_scrapping.git
   cd NPR_news_scrapping
   ```
2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the script:
   ```bash
   python npr.py
   ```
2. The script will scrape the NPR News website and save the data into `npr_news.csv` and `npr_news.xlsx` files in the project directory.

## Files

- `npr.py`: The main script for scraping NPR news articles.
- `npr_news.csv`: CSV file containing the scraped data.
- `npr_news.xlsx`: Excel file containing the scraped data.
- `requirements.txt`: List of Python dependencies.
- `README.md`: Project documentation.

## Dependencies

The project uses the following Python libraries:

- `requests`
- `selenium`
- `beautifulsoup4`
- `pandas`
- `openpyxl`

## Notes

- The script uses a headless Chrome browser for scraping.
- Ensure that the ChromeDriver version matches your installed Chrome browser version.

## License

This project is licensed under the MIT License. Feel free to use and modify it as needed.
