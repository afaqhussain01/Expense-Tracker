
# ==== EXPENSE TRACKER ====
# Record daily expenses

import json  # For data sava 
from pathlib import Path # Path of data
from datetime import date # Automatic add time

data_file = Path(__file__).parent / "expense_history.json" # Sava data in this path  

expense_list = [] # Calculate and write expense
try: # Handle the error
    with open(data_file, "r") as file:
        expense_list = json.load(file)
except (FileNotFoundError, json.JSONDecodeError): 
    pass
def show_expenses(): # Show your expense
    total = 0  # All money spend
    total_amount = {}
    for items in expense_list:
        if items["category"] not in total_amount:
            total_amount[items["category"]] = 0
        total += items["amount"]
        total_amount[items["category"]] += items["amount"]
        expense_date = items.get("date", "no date")
        print(items["category"],items["amount"],items["description"])
    print("Total:", total)
    for name in total_amount:
        print(name, total_amount[name])
def add_expense(): # Add your expense
    amount = 0
    try: # Handle error
        amount = float(input("enter price: "))
    except ValueError:
        print("write in numbers")
        return
    if amount <= 0: 
        print("amount must be above zero")
        return
    category = input("enter category: ").strip().lower() # remove extra space and convert all letters to small
    if not category:
        print("category cannot be empty")
        return
    description = input("enter description: ") 
    expense_date = date.today().isoformat() # Automatically add date
    expense = {"date": expense_date, "category":category, "amount":amount,"description":description}
    expense_list.append(expense)
    with open(data_file, "w") as file: # Save whole list without losing any dats
        json.dump(expense_list, file)
    print("add expense")
# The menu options
while True: 
    print("1.add expense")
    print("2.show expense")
    print("3.exit")
    choice = input("Enter Choice: ")

    if choice == ("1"):
        add_expense()
    elif choice == ("2"):
        show_expenses()
    elif choice == ("3"):
        print("exit")
        break # End the program
    else:
        print("invalid") # Anything other than 1, 2, OR 3 

