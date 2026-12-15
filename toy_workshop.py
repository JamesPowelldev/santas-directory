
import csv
import time
import datetime
import os
import sqlite3


class ToyWorkshop:
    def __init__(self):
        os.system("cls")
        print("Welcome to the Toy Workshop")
        time.sleep(1)
        self.toymenu()

    def toymenu(self):
        while True:
            option = input(
                "Menu\n"
                "1) View Active Toy Roster\n"
                "2) Stock\n"
                "3) View Christmas Wishes\n"
                "4) Return to Directory\n"
            )

            if option == '1' or option == 'View Active Toy Roster':
                con = sqlite3.connect("toyroster.db")
                cur = con.cursor()

                res = cur.execute("SELECT * FROM toys")

                os.system("cls")

                print("=== Toys ===")
                for row in cur.fetchall():
                    print(row)
                con.close()

            elif option == '2' or option == 'Stock':
                con = sqlite3.connect("toyroster.db")
                cur = con.cursor()
                res = cur.execute("SELECT id, name, stock FROM toys")

                while True:
                    cur.execute("SELECT id, name, stock FROM toys")

                    for row in cur.fetchall():
                        print(row)

                    option = input(
                        "\nWhat would you like to do?\n"
                        "1) Buy Stock\n"
                        "2) Add new product\n"
                        "3) Delete product\n"
                        "4) Back\n"
                    )

                    if option == '1' or option == 'Buy Stock':
                        product_id = int(input("Select product ID: "))

                        quantity = int(input("How many would you like to order? "))

                        cur.execute(
                            "UPDATE toys SET stock = stock + ? WHERE id = ?",
                            (quantity, product_id)
                        )

                        con.commit()

                    elif option == '2' or option == 'Add new product':
                        newitemnm = input(
                            "Please enter the name of the new product: "
                        )

                        newitemcat = input(
                            "Please enter the category of the new product: "
                        )

                        try:
                            newitemcost = float(input(
                                "Please enter the cost of the new item: "
                            ))

                            startorder = int(input(
                                "How many shall we order? "
                            ))

                            if newitemcost < 0 or startorder < 0:
                                print("Cost and stock cannot be negative.")
                                continue

                        except ValueError:
                            print("Please enter valid numerical values.")
                            continue

                        res = cur.execute(
                            'INSERT INTO toys (name, stock, cost, category) VALUES(?,?,?,?)',
                            (newitemnm, startorder, newitemcost, newitemcat)
                        )

                        con.commit()

                        print("New product successfully added!")

                    elif option == '3' or option == 'Delete product':
                        remid = input("Enter ID you'd like to remove: ")

                        res = cur.execute(
                            "DELETE FROM toys WHERE id = ?", (remid,)
                        )

                        con.commit()

                        print("Product successfully deleted!")

                    elif option == '4' or option == 'Back':
                        break

                    else:
                        print("Invalid option")

                    input("\nPress Enter to return to Stock...")
                    os.system("cls")

                con.close()

            elif option == '3' or option == 'View Christmas Wishes':
                os.system("cls")

                print("=== Christmas Wish Review ===")

                wish_option = input(
                    "\nSelect a category to review:\n"
                    "1) All Children\n"
                    "2) Excellent\n"
                    "3) Nice\n"
                    "4) Mean\n"
                    "5) Naughty\n"
                    "6) Back\n"
                    "\nSelection: "
                )

                categories = {
                    '1': ("All Children", 0, 10),
                    '2': ("Excellent", 9, 10),
                    '3': ("Nice", 7, 8),
                    '4': ("Mean", 4, 6),
                    '5': ("Naughty", 0, 3)
                }

                if wish_option == '6':
                    continue

                elif wish_option in categories:
                    category, minimum, maximum = categories[wish_option]

                    con = sqlite3.connect("toyroster.db")
                    cur = con.cursor()

                    cur.execute("ATTACH DATABASE 'list.db' AS children_db")

                    cur.execute("""
                        SELECT
                            children_db.list.name,
                            children_db.list.niceness_rating,
                            children_db.list.toy_wanted,
                            toys.stock
                        FROM children_db.list
                        LEFT JOIN toys
                        ON LOWER(TRIM(children_db.list.toy_wanted))
                        = LOWER(TRIM(toys.name))
                        WHERE children_db.list.niceness_rating BETWEEN ? AND ?
                        ORDER BY children_db.list.niceness_rating DESC
                    """, (minimum, maximum))

                    results = cur.fetchall()

                    print(f"\n=== {category} ===\n")

                    if not results:
                        print("No children found in this category.")

                    for row in results:
                        name, rating, toy, stock = row

                        if rating >= 7:
                            eligibility = "Worthy"
                        else:
                            eligibility = "Not Worthy"

                        if stock is None:
                            availability = "Toy not in inventory"
                        elif stock == 0:
                            availability = "Out of stock"
                        else:
                            availability = f"In stock ({stock})"

                        print("--------------------------------")
                        print(f"Name: {name}")
                        print(f"Niceness Rating: {rating}/10")
                        print(f"Requested Toy: {toy}")
                        print(f"Eligibility: {eligibility}")
                        print(f"Availability: {availability}")

                    con.close()

                else:
                    print("Invalid option.")

            elif option == '4' or option == 'Return to Directory':
                print("Returning to Directory...")
                time.sleep(1)
                return

            else:
                print("Invalid option")
                continue

            input("\nPress Enter to return to the Toy Workshop...")
            os.system("cls")
