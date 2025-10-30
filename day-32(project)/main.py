##################### Extra Hard Starting Project ######################

# 1. Update the birthdays.csv

# 2. Check if today matches a birthday in the birthdays.csv

# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv

# 4. Send the letter generated in step 3 to that person's email address.

import random
import smtplib
import datetime as dt
import csv

files =["letter_templates\letter_1.txt","letter_templates\letter_2.txt","letter_templates\letter_3.txt"]
now = dt.datetime.now()
tday = now.day
tmonth = now.month
my_email = "maujm19@gmail.com"
password = "rgndwuvdasznzdeg"


with open("birthdays.csv","r") as file:
    reader = csv.DictReader(file)    
    for row in reader:
        if tday == int(row["day"]) and tmonth == int(row["month"]):
            name = row["name"]            
            file_path=f"letter_templates/letter_{random.randint(1.3)}.txt"
            with open(file_path,"r") as text:
                print("working?")
                content = text.read()
                sample = content.replace("[NAME]",name)
                with smtplib.SMTP("smtp.gmail.com",587) as connection:
                    connection.starttls()
                    connection.login(user=my_email, password=password)
                    connection.sendmail(from_addr = my_email, to_addrs="prithvinathawat28@gmail.com", msg=sample)
                    print("message sent!")


