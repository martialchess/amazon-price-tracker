import requests
from bs4 import BeautifulSoup
import smtplib
import time
from dotenv import load_dotenv
import os
from email.mime.text import MIMEText
from email.header import Header

load_dotenv()

my_email = os.getenv("EMAIL")
password = os.getenv("PASSWORD")
smtp_address = os.getenv("SMTP_ADDRESS")
smtp_port = os.getenv("SMTP_PORT")

URL = "https://www.amazon.com/dp/B075CYMYK6?ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6&th=1"  # Live site URL

headers = {
	"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4183.102 Safari/537.36",
	"Accept-Language": "en-US,en;q=0.9"
}

response = requests.get(URL, headers=headers)
response.raise_for_status()
product_page = response.text
soup = BeautifulSoup(product_page, "html.parser")

title = soup.find("span", {"id": "productTitle", "class": "a-size-large product-title-word-break"})
whole = soup.find("span", {"class": "a-price-whole"})
symbol = soup.find("span", {"class": "a-price-symbol"})
fraction = soup.find("span", {"class": "a-price-fraction"})

if title:
	product_title = " ".join(title.get_text().split())  # Remove excessive whitespace/newlines
else:
	product_title = "N/A"

if whole and fraction:
	product_price = f"{symbol.get_text(strip=True)}{whole.get_text(strip=True)}{fraction.get_text(strip=True)}"
# elif whole and fraction:
# 	product_price = f"{whole.get_text(strip=True)}.{fraction.get_text(strip=True)}"
else:
	product_price = "N/A"

print("Title:", product_title)
print("Price:", product_price)


def send_email(product_title, product_price, url):
    subject = f"Price Alert: {product_title} is now {product_price}"
    body = f"Check the Amazon link: {url}"
    message = MIMEText(body, "plain", "utf-8")
    message["Subject"] = Header(subject, "utf-8")
    message["From"] = my_email
    message["To"] = my_email

    with smtplib.SMTP(smtp_address, smtp_port) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs=my_email,
            msg=message.as_string()
        )

def check_price():
	if product_price != "N/A":
		price_value = float(product_price.replace("$", "").replace(",", ""))
		if price_value < 100:  # Example threshold
			send_email(product_title, product_price, URL)

check_price()

