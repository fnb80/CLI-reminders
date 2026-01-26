#import datetime OS to be able to access in code
import datetime
from datetime import date

#retrieve todays date to display later when creating reminders
current_date = date.today()
#create a list for reminders
reminder_list=[]
#create colours to use later 
blue = "\033[4;34m"
green = "\033[0;32m"
yellow = "\033[1;33m"
red = "\033[1;31m"
white = "\033[37m"

#menu
def menu(): 
    #print title, reminders, and ASCII art as a logo (it says CLI reminders)
    print(blue+"Welcome to Reminders App!"+"\033[0m")
    print ("")
    print("[1] store a reminder ")
    print("[2] view reminders")
    print("[3] delete a reminder")
    print(red+r"""
     _________        ___ _    ___                 _         _            
    (_      __)     / __| |  |_ _|  _ _ ___ _ __ (_)_ _  __| |___ _ _ ___
     .||~"~~b.      | (__| |__ | |  | '_/ -_) '  \| | ' \/ _` / -_) '_(_-)<
     |||:.:::|      \___|____|___| |_| \___|_|_|_|_|_||_\__,_\___|_| /__/
     `||::::p'
      ||b:d||
      ||p:q||
     .|| : `b.
     ||| .   |
     _||::::p_
    (_________)
"""+"\033[1;31m")

#ensure that the user's input is a valid date with dashes 
def date_check(date_text):
    try:
        datetime.datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False

#in a loop, let the user pick an option    
while True:
    menu()
    user_input=input(white+"Enter [1], [2], or [3]: "+"\033[37m")

    #name a reminder function
    if user_input=="1":
        name=input("Name your reminder: ")
        #print current date so the user doesn't have to check their phone
        print("Today is", current_date)
        due_date=input("Enter due date (yyyy-mm-dd): ")

        #troubleshooting if the user does not enter a valid date 
        if not date_check(due_date):
            print ("Enter a valid date!")

        else:
            #store the valid date and reminder into the list
            due_parsed=datetime.datetime.strptime(due_date, "%Y-%m-%d").date()
            reminder_list.append({'name': name, 'due': due_parsed})
            print(yellow+"Reminder saved!"+"\033[1;33m")

    #if there are no reminders when the user wants to view them, display ASCII
    elif user_input=="2":
        if not reminder_list:
            print (green+r"""
                    _(_)_                          wWWWw   _
      @@@@       (_)@(_)   vVVVv     _     @@@@  (___) _(_)_
     @@()@@ wWWWw  (_)\    (___)   _(_)_  @@()@@   Y  (_)@(_)
      @@@@  (___)     `|/    Y    (_)@(_)  @@@@   \|/   (_)\
       /      Y       \|    \|/    /(_)    \|      |/      |
    \ |     \ |/       | / \ | /  \|/       |/    \|      \|/
jgs \\|//   \\|///  \\\|//\\\|/// \|///  \\\|//  \\|//  \\\|// 
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
            """+"\033[0;32m")                                  
            print ("           ", "--------No new reminders yet!---------")
            print (" ")
            continue
        else:
            #have the reminders be sorted by date
            reminder_list.sort(key=lambda r: r['due'])
            print(blue+"\n Current Reminders:"+"\033[0m")
            #label the reminders by number so its easy to remove later, plus the due date
            for index, reminder in enumerate(reminder_list):
                print(yellow+"----------------------------"+"\033[1;33m")
                print (f"{index+1}. {reminder['name']} - Due: {reminder['due']}")
                print(yellow+"----------------------------"+"\033[1;33m")

    #removing a reminder
    elif user_input=="3":
        #if there isn't anything in the list
        if not reminder_list:
            print (green+"No reminders to remove!!"+"\033[0;32m")
            continue

        #removing existing reminder        
        try:
            #have the user input the displayed number to remove it
            option = int(input("Enter reminder number to remove:"))
            reminder_list.pop(option-1)
            print(yellow+"Removed!"+"\033[1;33m")
        #protection against removing an invalid number
        except:
            print("Input a valid number!")




 
 
