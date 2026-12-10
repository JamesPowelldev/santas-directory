import csv
import time
import datetime
import os

class ToyWorkshop:
    def __init__(self):
        os.system("cls")
        print("Welcome to the Toy Workshop")
        time.sleep(1)

        while True:
            option = input(
                "Menu\n"
                "1) View Active Toy Roster\n"
                "2) Stock\n"
                "3) View Christmas Wishes\n"
                "4) Return to Directory\n"
            )

            if option == '1' or option == 'View Active Toy Roster':
                with open("toyroster.csv", "r") as file:
                    reader = csv.DictReader(file)

                    for row in reader:
                        print("id", row["id"], "|", "Name", row["name"], "|")

            elif option == '2' or option == 'Stock':
                with open("toyroster.csv", "r") as file:
                    reader = csv.DictReader(file)

                    for row in reader:
                        print("Item:", row["name"], "|", "Stock Count:", row["stock"])

            elif option == '3' or option == 'View Christmas Wishes':
                with open("list.csv", "r") as file:
                    reader = csv.DictReader(file)

                    for row in reader:
                        Niceness = row["Niceness_Rating"]
                        Niceness = int(Niceness)

                        if Niceness >= 9:
                            category = "Very Good"
                        elif Niceness >= 7:
                            category = "Good"
                        elif Niceness >= 4:
                            category = "Mild"
                        elif Niceness >= 2:
                            category = "Bad"
                        else:
                            category = "Very Bad"

                        print(row["Name"], "|", category, "|", row["Toy_Wanted"])

            elif option == '4' or option == 'Return to Directory':
                print("Returning to Directory...")
                time.sleep(1)
                return

            else:
                print("Invalid option")
                continue

            input("\nPress Enter to return to the Toy Workshop...")
            os.system("cls")