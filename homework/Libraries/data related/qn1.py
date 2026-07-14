# Scrape share data from website and store in csv. Name of csv has to be date of data. E.g. 2026-04-01.csv. Email scrapped csv file to contact@sapkotarabindra.com.np with subject Share Data for {date} and body data scrapped from {url}. Keep yourself in cc
# Load above data as pandas datframe. Filter company that has LTP betwen 500 - 5000.
# Load scrapped data and plot scatter plot of LTP and Volume
# Dictionaries & Encyclopedias

import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import smtplib
from email.message import EmailMessage

# Website URL
url = "https://www.sharesansar.com/today-share-price"

tables = pd.read_html(url)
df = tables[0]

# Get today's date for CSV filename
today = datetime.today().strftime("%Y-%m-%d")
filename = f"{today}.csv"

# Save to CSV
df.to_csv(filename, index=False)

print("CSV Saved:", filename)

# Email CSV file
sender_email = "kajaldahit2020@gmail.com"
password = "tcat frtx kory gscl"

receiver_email = "contact@sapkotarabindra.com.np"

msg = EmailMessage()
msg["Subject"] = f"Share Data for {today}"
msg["From"] = sender_email
msg["To"] = receiver_email
msg["Cc"] = sender_email

msg.set_content(f"Data scraped from {url}")

with open(filename, "rb") as file:
    msg.add_attachment(
        file.read(),
        maintype="application",
        subtype="octet-stream",
        filename=filename,
    )

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
    smtp.login(sender_email, password)
    smtp.send_message(msg)

print("Email Sent")


# Load CSV and filter LTP
data = pd.read_csv(filename)

# Convert columns to numeric
data["LTP"] = pd.to_numeric(data["LTP"], errors="coerce")
data["Volume"] = pd.to_numeric(data["Volume"], errors="coerce")

filtered = data[(data["LTP"] >= 500) & (data["LTP"] <= 5000)]

print("\nCompanies with LTP between 500 and 5000")
print(filtered[["Symbol", "LTP"]])


# Scatter Plot
plt.scatter(data["LTP"], data["Volume"])

plt.title("LTP vs Volume")
plt.xlabel("LTP")
plt.ylabel("Volume")
plt.show()