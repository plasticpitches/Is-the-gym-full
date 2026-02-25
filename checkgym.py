from urllib.request import Request, urlopen
from bs4 import BeautifulSoup
import datetime
import os
import re
import time
import csv
import smtplib
import random

URL = "https://sport.wp.st-andrews.ac.uk"
THRESHOLD = 50 #notify me if below 50% full


def check_occupancy():
    try:
        req = Request(URL, headers={"User-Agent": "Mozilla/5.0"})
        webpage = urlopen(req).read()

        soup = BeautifulSoup(webpage, "html.parser")

        # Find the h3 containing "Occupancy"
        h3 = soup.find("h3", string=lambda text: text and "Occupancy" in text)

        if not h3:
            print("Occupancy element not found.")
            return

        text = h3.text.strip()
        nowtime = datetime.datetime.now().time()
        nowtime = nowtime.replace(second=0, microsecond=0)

        print(nowtime)

        # Extract number using regex
        match = re.search(r"(\d+)", text)
        if not match:
            print("No number found.")
            return

        occupancy = int(match.group(1))
        print("Current occupancy:", occupancy)

        data = [
            {
                "time": str(nowtime)[:-3],
                "occupancy": occupancy,
                "day": datetime.datetime.today().weekday(),
            }
        ]

        file_exists = os.path.isfile("occupancy.csv")
        with open("occupancy.csv", "a", newline="") as csvfile:
            fieldnames = ["time", "occupancy", "day"]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            # Only write header if file doesn't exist yet
            if not file_exists:
                writer.writeheader()

            writer.writerows(data)

        if occupancy < THRESHOLD:
            print("Occupancy below threshold!")
            if (
                is_time_between(datetime.time(6, 30), datetime.time(21, 0), nowtime)
                and datetime.datetime.today().weekday() < 5
            ) or (
                is_time_between(datetime.time(8, 0), datetime.time(20, 0), nowtime)
                and datetime.datetime.today().weekday() > 4
            ):
                smtpObj = smtplib.SMTP("smtp.mail.me.com", 587) #icloud smtp server
                smtpObj.starttls()
                email = "myemail"
                password = "mypassword"
                smtpObj.login(email, password ) # note: you must set up app specific login on icloud website
                address = "recipientaddress" 
                msg = "From: {}\r\nTo: {}\r\n\r\nGym Occupancy is {}%".format(
                    smtpObj.user, address, occupancy
                )
                try:
                    send_status = smtpObj.sendmail(smtpObj.user, address, msg)
                    if send_status != {}:
                        print("Error sending message.")
                finally:
                    smtpObj.quit()

    except Exception as e:
        print("Error:", e)


def is_time_between(begin_time, end_time, check_time):
    if begin_time < end_time:
        return check_time >= begin_time and check_time <= end_time
    else:  # crosses midnight
        return check_time >= begin_time or check_time <= end_time


while True:
    check_occupancy()
    time.sleep(random.uniform(60, 300)) #check every 1-5 minutes
