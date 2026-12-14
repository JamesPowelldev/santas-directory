
import csv
import time
import datetime
import os
import sqlite3


class NaughtyandNice:
    def __init__(self):
        os.system("cls")
        print("Welcome to the Naughty & Nice List!")
        time.sleep(1)

        while True:
            option = input(
                "What would you like to do?\n"
                "1) View List\n"
                "2) Add Kid\n"
                "3) Remove Kid\n"
                "4) Back\n"
            )

            # View the list from SQLite
            if option == '1' or option == 'View List':
                suboption = input("Select what to do\n1)View full list\n2)Filter View\n")
                if suboption == '1' or suboption == 'View full list':
                    con = sqlite3.connect("list.db")
                    cur = con.cursor()

                    res = cur.execute("SELECT * FROM list")

                    os.system("cls")

                    print("=== CHILDREN'S LIST ===")
                    for row in cur.fetchall():
                      print(row)
                      con.close()
                elif suboption == '2' or suboption == 'Filter View':
                  filterchoice = input("Select what to filter\n1)By Age\n2)Niceness\n3)Niceness")
                  if filterchoice == '1' or filterchoice == 'By Age':
                      print()
                      filterchoice2 = input("Give a starting age range\n")
                      filterchoice3 = input("Give the ending age range\n")
                      con = sqlite3.connect("list.db")
                      cur = con.cursor()
                      res = cur.execute("SELECT * FROM list WHERE age BETWEEN ? AND ? ", (filterchoice2, filterchoice3))
                      for row in res.fetchall():
                          print(row)
                  elif filterchoice == '2' or filterchoice == 'Niceness':
                      print()
                      filterchoice2 = input("Select a Level"
                                            "1)Very Naughty"
                                            "2)Mean"
                                            "3)Good"
                                            "4)Exceptional\n")
                      if filterchoice2 == '1' or filterchoice2 == 'Very Naughty':
                        con = sqlite3.connect("list.db")
                        cur = con.cursor()
                        res = cur.execute("SELECT * FROM list WHERE Niceness_Rating BETWEEN 1 AND 3 ")
                        for row in res.fetchall():
                          print(row)
                        con.close()

                      elif filterchoice == '2' or filterchoice == 'Mean':
                        con = sqlite3.connect("list.db")
                        cur = con.cursor()
                        res = cur.execute("SELECT * FROM list WHERE Niceness_Rating BETWEEN 4 AND 6 ")
                        for row in res.fetchall():
                           print(row)
                        con.close()

                      elif filterchoice == '3' or filterchoice == 'Good':
                        con = sqlite3.connect("list.db")
                        cur = con.cursor()
                        res = cur.execute("SELECT * FROM list WHERE Niceness_Rating BETWEEN 7 AND 9 ")
                        for row in res.fetchall():
                           print(row)
                        con.close()

                      elif filterchoice == '4' or filterchoice == 'Exceptional':
                        con = sqlite3.connect("list.db")
                        cur = con.cursor()
                        res = cur.execute("SELECT * FROM list WHERE Niceness_Rating = 10")
                        for row in res.fetchall():
                          print(row)
                        con.close()

                      
                  
            

            # Add a new kid to the CSV file
            elif option == '2' or option == 'Add Kid':
                  newkid = input(
                        "What is the name of the new kid you'd like to add?\n"
                    )

                  newage = input(
                        "What is the age of " + newkid + "?\n"
                    )

                  newnice = input(
                        "Rate " + newkid + ". On a scale of niceness, 1 - 10\n"
                    )

                  newgift = input(
                        "What would " + newkid + " like for Christmas?\n"
                    )
                   

                  con = sqlite3.connect("list.db")
                  cur = con.cursor()

                  res = cur.execute(
                      'INSERT INTO list (name, age, niceness_rating,toy_wanted) VALUES(?,?,?,?)',(newkid, newage,newnice,newgift)
                    )
                  con.commit()
                  con.close()
                  print(
                        "Added new kid, with arguments. Name:" + newkid +
                        " Age:" + newage +
                        " Nice Level:" + newnice +
                        " Gift:" + newgift
                    )

            # Remove a kid
            elif option == '3' or option == 'Remove Kid':
              remkid = input("Enter Name you'd like to remove:  ")
              con = sqlite3.connect("list.db")
              cur = con.cursor()
              res = cur.execute(
                  "DELETE FROM list WHERE name = ?", (remkid,))
              print("Kid", remkid, "Removed...")
              con.commit()
              con.close()

            # Return to previous menu
            elif option == '4' or option == 'back':
                print("Closing...")
                time.sleep(2)
                os.system("cls")
                break
