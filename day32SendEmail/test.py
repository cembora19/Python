import datetime as dt
import smtplib
import os
from random import *
QUETES_PATH="day32SendEmail\\quotes.txt"
MY_EMAIL = os.environ.get("SMTP_EMAIL")
MY_PASSWORD = os.environ.get("SMTP_PASSWORD")

if not MY_EMAIL or not MY_PASSWORD:
    raise RuntimeError("Set SMTP_EMAIL and SMTP_PASSWORD before running this example.")

now=dt.datetime.now()
weekday=now.weekday()

if weekday==1:
    with open(QUETES_PATH) as quetes_file:
        all_quetes=quetes_file.readlines()
        quetes=choice(all_quetes)
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL,password=MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=MY_EMAIL,
            msg=f"Subject:Tuesday Motivation\n\n{quetes}"
        )
