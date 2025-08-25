from validCourts import ValidCourts
import schedule
import time as t

def login(browser, email, password):
    page = browser.new_page()
    page.goto("https://www.siennaapp.com/")
    
    page.get_by_role("button", name="Sign In").click()
    page.get_by_placeholder("Email").fill(email)
    page.get_by_placeholder("Password").fill(password)
    loginButtons = page.locator("button:has-text('Sign In')")
    loginButtons.nth(1).click()
    return page

def clickDay(page, day):
    print("trying to select day")
    is_booked = page.locator(f"div.react-datepicker__day.day-booked.react-datepicker__day--0{day}").evaluate("el => el.classList.contains('day-booked')")
    print(is_booked)
    if is_booked == False:
        page.click(f'[aria-label="day-{day}"]', no_wait_after=True, timeout=10)
        return schedule.CancelJob
    
    
def makeRes(page, courtList, time, day, month, year, monthName): #future arguments: date, time, court
    courtDictList = []
    reserved = False
    i = 0
    page.locator("div.nvb-toggler.navbar-text.desktop-view").click()
    page.get_by_role("link", name="Pickleball Court Reservations").click()
    courts = page.locator("div.col-sm-6.col-lg-4.col-xl-3")
    for foundCourt in ValidCourts:
        tempDict =  {'name': foundCourt.value, 'location': courts.nth(i)}
        courtDictList.append(tempDict.copy())
        i+=1
    i = 0
    for i in range(len(courtList)):
        j = 0
        for j in range(len(courtDictList)):
            if courtList[i] == courtDictList[j]['name']:
                courtDictList[j]['location'].click()
                text = page.locator("div.react-datepicker__current-month").inner_text()
                text = text.split(" ")
                currMonth = text[0]
                while currMonth.upper() != monthName:
                    page.get_by_role("button", name="Next Month").click()
                    text = page.locator("div.react-datepicker__current-month").inner_text()
                    text = text.split(" ")
                    currMonth = text[0]
                #page.click(f'[aria-label="day-{day}"]')
                schedule.every(1).seconds.do(clickDay,page, day)
                while True:
                    schedule.run_pending()
                    if not schedule.get_jobs(): 
                        break
                    t.sleep(1)
                beginPos = 'AM'
                endPos = 'AM'
                convertedTime = time
                convertedEndTime = time+100
                if time >= 1200:
                    beginPos = 'PM'
                if time > 1200:
                    convertedTime -= 1200
                if convertedEndTime >= 1200:
                    endPos = 'PM'
                if time > 1200:
                    convertedEndTime -= 1200
                print("attempting to select time.")
                try:
                    page.locator(f"button.smart-button.btn.btn-sm.park-reservation-btn:has-text('Reserve: {int(convertedTime / 100)}:{convertedTime % 100}0 {beginPos}—{int(convertedEndTime / 100)}:00 {endPos}')").first.wait_for(timeout=1000)
                    if (page.locator(f"button.park-reservation-btn:has-text('Reserve: {int(convertedTime / 100)}:{convertedTime % 100}0 {beginPos}—{int(convertedEndTime / 100)}:00 {endPos}')").is_disabled()) == False:
                        #page.click(f"button.park-reservation-btn:has-text('Reserve: {int(convertedTime / 100)}:{convertedTime % 100}0 {beginPos}—{int(convertedEndTime / 100)}:00 {endPos}')")
                        if page.locator(f"button.park-reservation-btn:has-text('Cancel: {int(convertedTime / 100)}:{convertedTime % 100}0 {beginPos}—{int(convertedEndTime / 100)}:00 {endPos}')"):
                            print("Court resevered!")
                        reserved = True
                        break
                    fail = 1 / 0
                except:
                    print(f"{courtDictList[j]['name']} is not available at {time} on {month}/{day}/{year}.\nLooking for other courts...")
                    page.mouse.click(10,10)
                    j+=1
        i+=1
        if reserved == True:
            break