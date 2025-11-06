import requests
from bs4 import BeautifulSoup
import smtplib
from email.message import EmailMessage
import schedule
import time

# --- CONFIGURATION ---
PRODUCT_URL = "http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
DESIRED_PRICE = 60.00
EMAIL_TO = "pratik99672@gmail.com"

# Your email credentials for sending notifications
# IMPORTANT: For security, use environment variables or an App Password for Gmail
# if you have 2-Factor Authentication enabled.
# DO NOT hardcode your main email password here in a real application.
FROM_EMAIL = "pratik99672@gmail.com"
EMAIL_PASSWORD = "pinkupratik"

def get_product_price(url):
    """Scrapes the price of a product from a given URL."""
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36"
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # CSS selector for the price on books.toscrape.com
        price_element = soup.select_one("p.price_color")

        if price_element:
            price_text = price_element.get_text().strip()
            # Clean the price string to get a float (remove currency symbols, commas)
            price = float(price_text.replace("£", "").replace(",", "").replace("Â", ""))
            return price
        else:
            print(f"Could not find price element on {url}. Selector might be incorrect.")
            return None

    except requests.exceptions.RequestException as e:
        print(f"Network error while scraping {url}: {e}")
        return None
    except Exception as e:
        print(f"An error occurred while scraping the price from {url}: {e}")
        return None

def send_email_notification(subject, body, to_email):
    """Sends an email notification."""
    try:
        msg = EmailMessage()
        msg.set_content(body)
        msg["Subject"] = subject
        msg["From"] = FROM_EMAIL
        msg["To"] = to_email

        # For Gmail, use smtp.gmail.com and port 465 (SSL)
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(FROM_EMAIL, EMAIL_PASSWORD)
            smtp.send_message(msg)

        print(f"Email notification sent to {to_email} successfully!")

    except smtplib.SMTPAuthenticationError:
        print("Failed to log in to email. Check FROM_EMAIL and EMAIL_PASSWORD.")
        print("For Gmail, ensure 'Less secure app access' is enabled or use an App Password if 2FA is on.")
    except Exception as e:
        print(f"An error occurred while sending the email: {e}")

def check_price():
    """Checks the price of the product and sends an email if it has dropped."""
    print(f"[{time.ctime()}] Checking the price for {PRODUCT_URL}...")
    current_price = get_product_price(PRODUCT_URL)

    if current_price is not None:
        print(f"Current price: £{current_price}")
        if current_price <= DESIRED_PRICE:
            subject = "Price Drop Alert!"
            body = f"The price of the product has dropped to £{current_price}. Buy it now: {PRODUCT_URL}"
            send_email_notification(subject, body, EMAIL_TO)
        else:
            print(f"Price £{current_price} is still above desired price £{DESIRED_PRICE}.")
    else:
        print("Could not retrieve current price.")

if __name__ == "__main__":
    print("Price tracker agent started. It will check the price daily at 10:30 AM.")
    print("Remember to configure your EMAIL_PASSWORD.")

    # Schedule the job to run every day at 10:30 AM
    schedule.every().day.at("10:30").do(check_price)

    # Run the check immediately for testing
    check_price()

    while True:
        schedule.run_pending()
        time.sleep(1)