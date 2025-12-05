import csv
import os
from datetime import datetime

def add_expenses():
    date = input("Enter date (DD-MM-YYYY) :")        
    category = input("Enter category :")
    description = input("Enter description :")
    amount = int(input("Enter amount :"))

    with open("expenses.csv", 'a', newline="") as file:
        fieldnames=['date', 'category', 'description', 'amount']
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writerow({
            'date': date,
            'category': category,
            'description': description,
            'amount': amount,
            })
    print("Expense added successfully!")

def view_expenses():
    if not os.path.exists("expenses.csv"):
        print("Data Not Found or Not Added Yet!")
        return
    
    with open("expenses.csv", 'r') as file:
        expenses = csv.DictReader(file)
        print("\n === All Expenses === \n")
        for row in expenses:
            print(f"Date: {row['date']}")
            print(f"Expense: {row['category']} | {row['description']}")
            print(f"Amount: {row['amount']}\n")

def search_expenses():

    search_category = input("Enter Category :").lower()
    
    if not os.path.exists("expenses.csv"):
        print("Data Not Found or Not Added Yet!")
        return
    total = 0
    with open("expenses.csv", 'r') as file:
        expenses = csv.DictReader(file)
        print(f"\n === Expenses By {search_category.capitalize()} === ")
        for row in expenses:
            if row['category'].lower() == search_category:
                print(f"Date: {row['date']}")
                print(f"Expense: {row['category']} | {row['description']}")
                print(f"Amount: {row['amount']}\n")
                total = total + int(row['amount'])

        if total == 0:
            print(" Expense not found!\n")
        else:
            print(f"Categorized Total Expenses : {total}\n")

def monthly_summary():

    month = input("Enter Month (MM-YYYY) :")
    original_month_format = "%m-%Y"

    month = datetime.strptime(month, original_month_format)
    month = month.strftime(original_month_format)

    if not os.path.exists("expenses.csv"):
        print("Data Not Found or Not Added Yet!")
        return
    total = 0
    with open("expenses.csv", 'r') as file:
        expenses = csv.DictReader(file)
        print(f"\n === Expenses By {month} === ")
        for row in expenses:
            original_date_format = "%d-%m-%Y"
            expense_month = datetime.strptime(row['date'], original_date_format)
            expense_month = expense_month.strftime(original_month_format)
            
            if month == expense_month:
                print(f"Date: {row['date']}")
                print(f"Expense: {row['category']} | {row['description']}")
                print(f"Amount: {row['amount']}\n")
                total = total + int(row["amount"])

        if total == 0:
            print(" Expense not found!\n")
        else:
            print(f"Monthly Total Expenses : {total}\n")
            

if __name__ == "__main__":

    print(" ===== Expense Manager ===== ")
    
    while True:
        print("Choose Operation :")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search By Category")
        print("4. Monthly Summary")
        print("5. Exit")

        choice = input("Enter choice :")

        match(choice):
            case "1": add_expenses()
            case "2": view_expenses()
            case "3": search_expenses()
            case "4": monthly_summary()
            case "5":
                print("Exiting...")
                break
            case _: print("Invalid Input!\n")
        
    

    
