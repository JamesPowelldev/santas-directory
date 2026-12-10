import csv
import time
import datetime
import os

class NaughtyandNice:
  def __init__(self):
    os.system("cls")
    print("Welcome to the Naughty & Nice List!")
    time.sleep(1)
    while True:
      option = input("What would you like to do?\n1) View List\n2) Add Kid\n3) Remove Kid\n4) Back\n")
    #If option one is selected, our list, saved as a csv file, is opened and viewed. 
      if option == '1' or option == 'View List':
        with open("list.csv", "r") as file:
          reader = csv.DictReader(file)
          for row in reader:
            print("Name",row["Name"], "|", "Age",row["Age"], "|")
        input("\nPress Enter to return to the menu...")
        os.system("cls")
    #if option two is selected, our list is appended to, we want to add a Nice kid to the csv file
      elif option == '2' or option == 'Add Kid':
        with open("list.csv", "a", newline = "") as file:
          writer = csv.DictWriter(file, fieldnames =["Name", "Age", "Niceness_Rating", "Toy_Wanted"])
          newkid = input("What is the name of the new kid you'd like to add?\n")
          newage = input("What is the age of " + newkid + "?\n")
          newnice = input("Rate " + newkid + ". On a scale of niceness, 1 - 10\n")
          newgift = input("What would " + newkid + " like for Christmas?\n")
          writer.writerow({"Name": newkid, "Age":newage, "Niceness_Rating": newnice, "Toy_Wanted":newgift})
          print("Added new kid, with arguments. Name:" + newkid + " Age:" + newage + " Nice Level:" + newnice + " Gift:" + newgift)
      elif option == '3' or option == 'Remove Kid':
        print()
        with open("list.csv", "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    print("Name",row["Name"])
                remkid = input("Enter Name you'd like to remove")
                print("Kid Removed...")
      elif option == '4' or option == 'back':
        print("Closing...")
        time.sleep(2)
        os.system("cls")
        break