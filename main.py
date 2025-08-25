from playwright.sync_api import sync_playwright
from reservation import Reservation 
import time
import schedule
from datetime import datetime 
import reserveCourt

r = Reservation() 

print(r.formatting)
print("Welcome to PCRS (Pickleball Court Reservation Service)\t|\nA Jim Production\t\t\t\t\t|")
print(r.formatting)

def reservationData():
    while r.setDate() == False:
        print("Please verify input and try again")
        continue
    while r.setTime() == False:
        print("Please verify input and try again")
        continue
    while r.setCourt() == False:
        print("Please verify input and try again")
        continue
    while r.setUserAndPass() == False:
        print("Please verify input and try again")
        continue

reservationData()

while True:
    r.printReservation()
    answer = input()
    answer = answer.strip()
    if (answer.lower() == 'y' or answer.lower() == 'yes'):
        break
    elif (answer.lower() == 'n' or answer.lower() == 'no'):
        print("Create a new reservation:")
        reservationData()
        continue
    else:
        print("Invalid input")
        continue

def getDateAndTime():
    print("Getting time...")
    scheduleDelay = 3600
    currDateAndTime = datetime.now()
    currDateAndTime = str(currDateAndTime)
    currDateAndTime = currDateAndTime.split(" ")
    currDate = currDateAndTime[0]
    splitCurrDate = currDate.split("-")
    currDay = int(splitCurrDate[2])
    currMonth = int(splitCurrDate[1])
    currYear = int(splitCurrDate[0])
    currTime = currDateAndTime[1]
    splitCurrTime = currTime.split(".")
    currTime = splitCurrTime[0]
    splitCurrTime = currTime.split(":")
    currHour = int(splitCurrTime[0])
    currMinutes = int(splitCurrTime[1])
    if r.day - currDay <= 3:
        scheduleDelay = 300
        if 24 - currHour <= 1:
            scheduleDelay = 60
            if 59 - currMinutes <= 2:
                scheduleDelay = 1
    if r.day - currDay <= 2:
        scheduleDelay = 0
        return schedule.CancelJob
    print(f"Checking again in {scheduleDelay} seconds")
    return scheduleDelay

monthDictList = [
    {'name': 'JANUARY', 'num': 1},
    {'name': 'FEBRUARY', 'num': 2},
    {'name': 'MARCH', 'num': 3},
    {'name': 'APRIL', 'num': 4},
    {'name': 'MAY', 'num': 5},
    {'name': 'JUNE', 'num': 6},
    {'name': 'JULY', 'num': 7},
    {'name': 'AUGUST', 'num': 8},
    {'name': 'SEPTEMBER', 'num': 9},
    {'name': 'OCTOBER', 'num': 10},
    {'name': 'NOVEMBER', 'num': 11},
    {'name': 'DECEMBER', 'num': 12}]
scheduleDelay = getDateAndTime()

if type(scheduleDelay) == int:
    schedule.every(scheduleDelay).seconds.do(getDateAndTime)        
    while True:
        schedule.run_pending()
        time.sleep(1)
    
        if not schedule.get_jobs():
            break

with sync_playwright() as p:
    monthName = ''
    browser = p.firefox.launch(headless=False)
    page = reserveCourt.login(browser, r.getEmail(), r.getPassword())
    for month in monthDictList:
                if month['num'] == r.month:
                    monthName = month['name']
    reserveCourt.makeRes(page, r.courtPriorityList, r.time, r.day, r.month, r.year, monthName)
    #page.screenshot(path="example.png")
    browser.close()
    
