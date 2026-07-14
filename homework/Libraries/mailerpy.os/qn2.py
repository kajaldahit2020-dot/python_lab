# Marketing team has a csv of user eligible in lucky draw. It has headers Name, Number, Email, Address. You need to create program that randomly selects three luck winner & send mail to them as: Congratulation!! {Name}. You won. [Create csv file yourself]
import csv
import random
import smtplib
from email.message import EmailMessage


users = []

with open("users.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        users.append(row)


winners = random.sample(users, 3)


sender_email = "kajaldahit2020@gmail.com"
app_password = "tcat frtx kory gscl"


for winner in winners:
    msg = EmailMessage()
    msg["Subject"] = "Lucky Draw Winner"
    msg["From"] = sender_email
    msg["To"] = winner["Email"]

    msg.set_content(f"Congratulation!! {winner['Name']}. You won.")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender_email, app_password)
        smtp.send_message(msg)

    print(f"Email sent to {winner['Name']} ({winner['Email']})")

print("\nLucky Draw Winners")
for winner in winners:
    print(winner["Name"])