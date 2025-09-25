# import datetime as dt
# import os
# import smtplib
# my_email = os.environ["SMTP_EMAIL"]
# password = os.environ["SMTP_PASSWORD"]

# with smtplib.SMTP("smtp.gmail.com") as connection:
#     connection.starttls()
#     connection.login(user=my_email,password=password)
#     connection.sendmail(
#         from_addr=my_email,
#         to_addrs="cemboraceylan@yahoo.com",
#         msg="Subject:Deneme2\n\nThis is the body of my email"
#         )

# now=dt.datetime.now()
# year=now.year
# month=now.month
# day_of_week=now.weekday()
# print(day_of_week)

# date_of_birth=dt.datetime(year=2001,month=5,day=29,hour=6,minute=25)
# print(date_of_birth)
