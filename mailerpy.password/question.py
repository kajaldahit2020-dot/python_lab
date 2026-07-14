#save parsed_info to csv file with name file_status.csv
#and mail to: contact@sapkotarabindra.com.np
 
import requests
from bs4 import BeautifulSoup
import csv
from mailerpy import Mailer


URL = "https://yetiairlines.com/flight-status"

response = requests.get(URL)
response_text = response.text

soup = BeautifulSoup(response_text, "html.parser")

table_data = soup.find("table", {"id": "flightInfo"})


# Parse table
def parser_table(table_html):
    parsed_data = []

    table_rows = table_html.find_all("tr")

    for row in table_rows:
        records = row.find_all(["td", "th"])
        parsed_row = []

        for cell_record in records:
            parsed_row.append(cell_record.get_text(strip=True))

        parsed_data.append(parsed_row)

    return parsed_data


parsed_info = parser_table(table_data)

print(parsed_info)


# Save CSV file
file_name = "file_status.csv"

with open(file_name, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(parsed_info)

print("CSV file created successfully")


# Send email

my_mailer = Mailer( "smtp.gmail.com",587, "kajaldahit2020@gmail.com", "tcat frtx kory gscl")

receiver = ["poudeldipshikha@gmail.com", "contact@sapkotarabindra.com.np"]
    

subject = "Python Homework"

body = """
hlo sir,

Please find attached the flight status CSV file.

With regards.
"""

attachment = ["file_status.csv"]


my_mailer.send_mail(receiver, subject, body, attachments=attachment)

print("Mail sent successfully")