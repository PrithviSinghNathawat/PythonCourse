import smtplib
import random

import datetime as dt

now = dt.datetime.now()
print(now.isoweekday())
if now.isoweekday() == 7:
    print("today is monday")
    with open("quotes.txt",'r') as file:
        content = file.readlines()
        random_line = random.choice(content)
        print(random_line)
    my_email = "maujm19@gmail.com"
    password = "rgndwuvdasznzdeg"

    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=my_email , password=password )
        connection.sendmail(from_addr = my_email, to_addrs="azadharsh44@gmail.com", msg=random_line)
    