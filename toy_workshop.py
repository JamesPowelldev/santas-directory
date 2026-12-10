import csv
import time
import datetime
import os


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
                with open("toyroster.csv", "r") as file:
                    reader = csv.DictReader(file)

                    for row in reader:
                        print("ID:", row["id"], "|",
                              "Name:", row["name"], "|",
                              "Count:", row["stock"])

            elif option == '2' or option == 'Stock':
                with open("toyroster.csv", "r") as file:
                    reader = csv.DictReader(file)
                    toys = list(reader)

                while True:
                    for toy in toys:
                        print("ID:", toy["id"],
                              "Item:", toy["name"],
                              "| Stock Count:", toy["stock"])

                    option = input(
                        "\nWhat would you like to do?\n"
                        "1) Buy Stock\n"
                        "2) Add new product\n"
                        "3) Delete product\n"
                        "4) Back\n"
                    )

                    if option == '1' or option == 'Buy Stock':
                        product_id = input(
                            "Select the ID of the product you would like to order: "
                        )

                        for toy in toys:
                            if toy["id"] == product_id:
                                print("Selected", toy["name"],
                                      "we currently have", toy["stock"],
                                      "of this item in stock.")

                                try:
                                    order = int(input(
                                        "How many would you like to order? "
                                    ))

                                    if order <= 0:
                                        print("Order must be greater than zero.")
                                        break

                                except ValueError:
                                    print("Please enter a valid number.")
                                    break

                                print("Ordering", order, "of", toy["name"])

                                toy["stock"] = int(toy["stock"]) + order

                                with open("toyroster.csv", "w", newline="") as file:
                                    writer = csv.DictWriter(
                                        file,
                                        fieldnames=[
                                            "id",
                                            "name",
                                            "stock",
                                            "cost",
                                            "category"
                                        ]
                                    )

                                    writer.writeheader()
                                    writer.writerows(toys)

                                print("We now have", toy["stock"])
                                print("Stock successfully updated!")
                                break

                        else:
                            print("Product ID not found")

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

                        # Generate a unique product ID
                        ids = [int(toy["id"]) for toy in toys]
                        new_id = max(ids, default=0) + 1

                        # Create the new product
                        new_product = {
                            "id": str(new_id),
                            "name": newitemnm,
                            "stock": startorder,
                            "cost": newitemcost,
                            "category": newitemcat
                        }

                        # Append the product to the CSV file
                        with open("toyroster.csv", "a", newline="") as file:
                            writer = csv.DictWriter(
                                file,
                                fieldnames=[
                                    "id",
                                    "name",
                                    "stock",
                                    "cost",
                                    "category"
                                ]
                            )

                            writer.writerow(new_product)

                        # Update the current list of toys
                        toys.append(new_product)

                        print("New product successfully added!")
                        print("Product ID:", new_id)

                    elif option == '3' or option == 'Delete product':
                        product_id = input(
                            "Enter the ID of the product you wish to delete: "
                        )

                        for toy in toys:
                            if toy["id"] == product_id:
                                print("Selected:", toy["name"])

                                confirm = input(
                                    "Are you sure you want to delete this product? (y/n): "
                                )

                                if confirm.lower() == "y":
                                    toys.remove(toy)

                                    with open("toyroster.csv", "w", newline="") as file:
                                        writer = csv.DictWriter(
                                            file,
                                            fieldnames=[
                                                "id",
                                                "name",
                                                "stock",
                                                "cost",
                                                "category"
                                            ]
                                        )

                                        writer.writeheader()
                                        writer.writerows(toys)

                                    print("Product successfully deleted!")

                                else:
                                    print("Deletion cancelled.")

                                break

                        else:
                            print("Product ID not found.")

                    elif option == '4' or option == 'Back':
                        break

                    else:
                        print("Invalid option")

                    input("\nPress Enter to return to Stock...")
                    os.system("cls")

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

                        print(row["Name"], "|",
                              category, "|",
                              row["Toy_Wanted"])

            elif option == '4' or option == 'Return to Directory':
                print("Returning to Directory...")
                time.sleep(1)
                return

            else:
                print("Invalid option")
                continue

            input("\nPress Enter to return to the Toy Workshop...")
            os.system("cls")