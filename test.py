import schedule
from datetime import datetime

def checkDateAndTime():
    currDateAndTime = datetime.now()
    currDateAndTime = str(currDateAndTime)
    currDateAndTime = currDateAndTime.split(" ")
    currDate = currDateAndTime[0]
    splitCurrDate = currDate.split("-")
    currDay = splitCurrDate[2]
    currMonth = splitCurrDate[1]
    currYear = splitCurrDate[0]
    currTime = currDateAndTime[1]
    splitCurrTime = currTime.split(".")
    currTime = splitCurrTime[0]
    
    print(currTime, currDate)
    
checkDateAndTime()