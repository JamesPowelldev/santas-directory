import csv
import time
import datetime
import os
from utils import clear_console
from naughtyandnice import NaughtyandNice
from toy_workshop import ToyWorkshop

class Menu:
    def __init__(self):
        #probably should make a csv file, works for now. 
        self.accounts = {
            'dave': 'pass',
            'santa': 'hohoho',
            'bob': 'test'
        }

        print("Ho, Ho, Ho. Welcome to Santa's Directory")

        self.name = input("What is your name?\n\nYou: ")

        print("Hello", self.name, "Welcome to the program")
        time.sleep(1)
        while True:
          choice = input("What would you like to do today?\n"
            "1) Log in\n"
            "2) Sign up\n")
          if choice in ('1', 'Log in'):
              time.sleep(1)
              self.login()
              break
          elif choice in ('2', 'Sign up'):
              time.sleep(1)
              self.signup()
              break
          else:
              time.sleep(1)
              print("Invalid option")

    def login(self):
        print("Welcome Back", self.name, "lets get you logged in")
        self.user = input('Username: ')
        self.password = input('Password: ')

        if self.accounts.get(self.user) == self.password:
            print("User", self.user, "successfully logged in")
            self.directory()

        else:
            print("Invalid user, try again")
            self.login()

    def signup(self):
        print("Lets get you registered", self.name)

        self.newuser = input('Username?: ')
        self.newpassword = input('Password?: ')

        if self.newuser in self.accounts:
            print("Username already exists, try again")
            self.signup()
        else:
            self.accounts[self.newuser] = self.newpassword
            print('User Created Successfully')
            self.login()
    def directory(self):
        os.system("cls")
        print("\nWelcome", self.name, "to the santa program")
        #Gets the current day and then takes it away from 25, resulting in how many days till christmas. Past the 25th, it might produce crash
        chris = datetime.datetime.now()
        countdown = 25 - chris.day
        print("There are ", countdown, "Days till christmas, lets get to working")
        while True:
          option = input("Select what to do\n1) Naughty and Nice List\n2) Toys\n3) Exit\n")
          if option == '1' or option == 'Naughty and Nice List':
          #Loads the Naughty and nice program, time.sleep is a psuedo effect, so the program feels, atleast to a user, more intuative. 
            print("Loading Naughty and Nice program...")
            time.sleep(1)
            NaughtyandNice()
          elif option == '2' or option == "Toys":
            print("Loading Toys...")
            time.sleep(1)
            ToyWorkshop()
          elif option == '3' or option == 'Exit':
            print("Closing...")
            time.sleep(2)
            os.system("cls")
            Menu()
            break
 
