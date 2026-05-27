file_name = "expenses.txt"

# Welcome Function
def welcome():
    print("Personal Expense Tracker")
    print("------------------------")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Remove Expense")
    print("5. Exit")
    print("------------------------")


# Load File Data
def load_expenses():
    expenses = []

    try:
        with open(file_name, "r") as file:
            for line in file:
                category, amount = line.strip().split(",")

                expenses.append({
                    "category": category,
                    "amount": float(amount)
                })

    except FileNotFoundError:
        pass

    except Exception as e:
        print("Error:", e)
    
    return expenses


def save_expenses(expenses):
    with open(file_name, "w") as file:
        for expense in expenses:
            file.write(f"{expense["category"]},{expense["amount"]}")
            
            
def add_expenses(expenses):
    try:
        category = input("Enter your category: ")
        amount = float(input("Enter your amount: "))
        expenses.append({"category": category, "amount": amount})
        save_expenses(expenses)
        print("Expenses added successfully.")
    
    except ValueError:
        print("Invaild Input")
    except Exception as e:
        print(e)
        

def view_expenses(expenses):
    print("\nExpenses: ")
    i = 1
    
    for expense in expenses:
        print(f"{i}. {expense["category"]} = {expense["amount"]}\n")
        i += 1


def total_expenses(expenses):
    total = 0
    
    for expense in expenses:
        total += expense["amount"]
        
    print(f"Your total expense is: {total}")


def remove_expenses(expenses):
    if not expenses:
        print("\nThere is no expenses to remove")
        return
    view_expenses(expenses)
    
    try:
        number = int(input("Enter your number: "))
        
        if number >= 1 and number <= len(expenses):
            removed = expenses.pop(number -1)
            save_expenses(expenses)
            
            print(f"REMOVED: {removed["category"]} - {removed["amount"]}")
        
        else:
            print("Invaild Number \n")
            
    except ValueError:
        print("Invaild Number!")
        
        
        
def main():
    welcome()
    expenses = load_expenses()
    
    while True:
        choice = input("Choose: ")
        
        if choice == "1":
            add_expenses(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            total_expenses(expenses)
        elif choice == "4":
            remove_expenses(expenses)
        elif choice == "5":
            print("Thank you to use our programe")
            return
        else: 
            print("Invaild input!")
            
            
            
main()