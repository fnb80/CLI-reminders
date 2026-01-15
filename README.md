## CLI-reminders
"CLI Reminders" is a small app made in python for my Computer Programming class

## Description
This program is a small respondable app that creates and stores reminders in which you can view and delete! It includes ASCII art, user inputs, and the use of loops. It exists (for school), but also as a small project and usable app for daily use. 

## How to Run
Upon running the program in an IDE, there will be three options:

## Features
***1.** Create a Reminder*  
---You can input a title, and then a "due date". Please follow the format exactly so the code runs smoothly. Try not to make any typos.  
***2.** View Reminders*  
---If there are no reminders, there will be a screen that says "No Reminders Set". After setting a reminder, they will be listed in bold yellow.  
***3.** Delete A Reminder*   
---Reccommended to use "view reminders" beforehand to see which reminder is labeled to which number. Input the reminder **number** to delete.  

You will be able to input any number, but please select 1, 2, or 3, depending on what you want to do. *Note* : When first running the program and you have no reminders set yet, there will be no reminders to delete or view, but the function will still work.

## Technologies Used
This program is written in Python on Visual Studio Code.

## Future Improvements
- Functions to prevent user malfunctions and bugs that cause the program to restart
- A timer feature for particular reminders
- A calender feature that displays due dates

## License
MIT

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
