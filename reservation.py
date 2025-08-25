from validCourts import ValidCourts
import re


class Reservation:
    def __init__(self):
        self.__email = ''
        self.__password = ''
        self.date = ''
        self.day = int
        self.month = int
        self.year = int
        self.time = int
        self.courtPriorityList = []
        self.formatting = "-" * 55
    
    def setDate(self):
        date = int(input("Enter a date (Format: MMDDYY): "))
        self.month = int(date/10000)
        self.day = (int(date/100))%100
        self.year = date%100
    
    def setTime(self):
        time = input("Enter a time (24 hour format): ")
        try:
            int(time)
            self.time = int(time)
        except ValueError:
            time.pop(2)
            int(time)
            self.time = int(time)
        except:
            return False
        if (self.time >= 630 and self.time < 2300) and (self.time % 100 == 0 or self.time == 630) and (self.time != 700):
            return True
    
    def setCourt(self):
        message = "Please enter your preferred court (eg. A): "
        print(self.formatting)
        i = 0
        for i in range(4):
            court = input(message)
            court = court.strip()
            if court.lower() in ValidCourts._value2member_map_:
                self.courtPriorityList.append(court)
                message = "Please enter your next preferred court (eg. A. Press enter to ignore remaining court(s).): "
                i+=1
            elif not court:
                break
            else:
                print("Please verify input and try again.")
        return True    
    
    def setUserAndPass(self):
        print(self.formatting)
        self.email = input("Input login email: ")   
        self.email.strip()       
        if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', self.email):
            print("Invalid email address")
            return False
        self.password = input("Input password: ")

    def getEmail(self):
        return self.email
    
    def getPassword(self):
        return self.password
    
    def printReservation(self):
        print(self.formatting)
        print(f"Verify date and time:\nMonth: {self.month}\nDay: {self.day} \nYear {self.year}\nTime: {int(self.time/100)}:{int(self.time%100)}0")
        print("Is this the correct date? (y/n) ")
        print(self.formatting)
        
        