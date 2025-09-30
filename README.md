# Amazon Price Tracker

## Project Overview
This project is an automated Amazon price tracker that monitors product prices and sends email alerts when prices drop below a specified threshold. It demonstrates web scraping, automation, and email notification skills using Python.

## Scope & Requirements
- Scrape live product data from Amazon
- Parse product title and price from complex HTML
- Send email notifications using environment variables for security
- Handle errors and edge cases (e.g., missing elements, encoding issues)
- Use a virtual environment and dotenv for best practices

## Solution Approach
- Utilized `requests` and `BeautifulSoup` for robust web scraping
- Inspected and adapted to Amazon's dynamic HTML structure
- Implemented secure email sending with `smtplib` and `python-dotenv`
- Added error handling for Unicode and missing data
- Used environment variables to protect sensitive information

## Challenges & Modifications
- Amazon's HTML structure changes frequently; required flexible selectors
- Unicode errors in email content were solved by encoding messages with UTF-8
- Ensured the `.env` file is excluded from version control for security
- Adapted scraping logic to work for both demo and live Amazon pages

## Real-World Use Cases
- Price monitoring for personal savings
- Automated alerts for e-commerce businesses
- Competitive analysis for market research
- Integration with dashboards or notification systems

## Future Improvements
- Add support for tracking multiple products
- Integrate with databases for historical price analysis
- Implement scheduling (e.g., with cron or cloud functions)
- Add a web interface for user interaction
- Enhance anti-bot detection handling for more reliable scraping

## How to Run
1. Clone the repository: https://github.com/martialchess/amazon-price-tracker.git
2. Create and activate a virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Add your credentials to `.env`
5. Run `main.py`

---

**This project highlights my ability to solve real-world problems, adapt to changing requirements, and deliver secure, production-ready code.**
