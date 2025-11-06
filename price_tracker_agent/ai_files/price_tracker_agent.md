# Price Tracker Agent: A Real-World AI Project

This document provides a detailed guide on how to build a Price Tracker Agent, an AI agent that solves a real-world problem. This project is suitable for beginners who want to work on an intermediate-level AI project.

## Project Overview

The Price Tracker Agent is a program that automatically monitors the price of a product on an e-commerce website and notifies you via email when the price drops below a certain threshold. This agent can save you money by helping you to buy products at the best possible price.

### How it Works

The agent works by:

1.  **Scraping the product page:** The agent will periodically fetch the HTML content of the product page on an e-commerce website.
2.  **Parsing the HTML:** The agent will then parse the HTML to find and extract the current price of the product.
3.  **Comparing the price:** The agent will compare the current price with a desired price that you set.
4.  **Sending an email notification:** If the current price is less than or equal to your desired price, the agent will send you an email notification.
5.  **Scheduling:** The agent will be scheduled to run automatically at regular intervals (e.g., once a day) to keep track of the price.

## Required Libraries

To build this agent, you will need the following Python libraries:

*   `requests`: For making HTTP requests to the product page.
*   `beautifulsoup4`: For parsing the HTML of the product page.
*   `smtplib`: For sending email notifications.
*   `schedule`: For scheduling the agent to run periodically.

You can install the necessary libraries using pip:

```bash
pip install requests beautifulsoup4 schedule
```

## Building the Agent: A Step-by-Step Guide

Here is a step-by-step guide on how to build the Price Tracker Agent:

### Step 1: Scrape the Product Price

The first step is to write a function that can scrape the price of a product from an e-commerce website. This will involve using the `requests` library to fetch the HTML of the product page and the `BeautifulSoup` library to parse the HTML and find the price.

**Note:** The HTML structure of e-commerce websites can vary. You will need to inspect the HTML of the product page to find the correct CSS selector for the price element.

Here is an example of how to scrape the price of a product from a generic e-commerce website:

```python
import requests
from bs4 import BeautifulSoup

def get_product_price(url):
    """Scrapes the price of a product from a given URL."""
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36"
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Find the price element using its CSS selector
        # You will need to replace this with the correct selector for the website you are using
        price_element = soup.select_one(".price_class") # Example selector

        if price_element:
            price = price_element.get_text().strip()
            # Clean the price string to get a float
            price = float(price.replace("$", "").replace(",", ""))
            return price
        else:
            return None

    except Exception as e:
        print(f"An error occurred while scraping the price: {e}")
        return None
```

### Step 2: Send an Email Notification

The next step is to write a function that can send an email notification when the price of the product drops. You can use the `smtplib` library to send emails through an SMTP server (e.g., Gmail's SMTP server).

**Note:** You will need to enable "Less secure app access" in your Google account settings or use an "App Password" if you have 2-factor authentication enabled.

Here is an example of how to send an email using `smtplib`:

```python
import smtplib
from email.message import EmailMessage

def send_email_notification(subject, body, to_email):
    """Sends an email notification."""
    try:
        # Replace with your email and password
        from_email = "your_email@gmail.com"
        password = "your_password"

        msg = EmailMessage()
        msg.set_content(body)
        msg["Subject"] = subject
        msg["From"] = from_email
        msg["To"] = to_email

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(from_email, password)
            smtp.send_message(msg)

        print("Email notification sent successfully!")

    except Exception as e:
        print(f"An error occurred while sending the email: {e}")
```

### Step 3: Schedule the Agent

The final step is to schedule the agent to run automatically at regular intervals. You can use the `schedule` library to do this.

Here is an example of how to schedule a function to run every day at a specific time:

```python
import schedule
import time

def job():
    print("Running the price tracker agent...")
    # Add your price tracking logic here

schedule.every().day.at("10:30").do(job)

while True:
    schedule.run_pending()
    time.sleep(1)
```

## Putting it all Together: The Complete Code

Here is the complete code for the Price Tracker Agent:

```python
import requests
from bs4 import BeautifulSoup
import smtplib
from email.message import EmailMessage
import schedule
import time

# --- CONFIGURATION ---
PRODUCT_URL = "https://www.example.com/product"
DESIRED_PRICE = 100.00
EMAIL_TO = "your_email@gmail.com"

def get_product_price(url):
    # ... (same as in Step 1)
    pass

def send_email_notification(subject, body, to_email):
    # ... (same as in Step 2)
    pass

def check_price():
    """Checks the price of the product and sends an email if it has dropped."""
    print("Checking the price...")
    price = get_product_price(PRODUCT_URL)

    if price and price <= DESIRED_PRICE:
        subject = "Price Drop Alert!"
        body = f"The price of the product has dropped to ${price}."
        send_email_notification(subject, body, EMAIL_TO)

# Schedule the job to run every day
schedule.every().day.at("10:30").do(check_price)

print("Price tracker agent started.")

# Run the scheduler
while True:
    schedule.run_pending()
    time.sleep(1)
```

## Next Steps

Now that you have a detailed guide on how to build a Price Tracker Agent, you can start building it yourself. You will need to:

1.  **Choose a product** you want to track.
2.  **Find the CSS selector** for the price element on the product page.
3.  **Configure the script** with your product URL, desired price, and email address.

I can also create the initial Python script for you with the complete code. Would you like me to do that?