import json
from datetime import datetime
expenses = []

def save_expense():
    with open("expense.json" ,"w") as file:
        json.dump(expenses,file,indent=4)

def load_expense():
    global expenses
    try:
        with open("expense.json" ,"r") as file:
            expenses = json.load(file)
    except FileNotFoundError:
        expenses = []
    except json.JSONDecodeError:
        expenses = []

def add_expense():
    try:
        expense_id = int(input("Enter the id number: "))
        if find_expense_by_id(expense_id):
            print("Expense_id already present")
            return

    except ValueError:
        print("Enter a valid id")
        return
    expense_date =input("Enter the date in the format yyyy-mm-dd: ")

    try:
        date =datetime.strptime(expense_date,"%Y-%m-%d").date()

    except ValueError:
        print("Invalid date")
        return
        

    title = input("Enter the title: ").title().strip()
    try:
        amount = float(input("Enter the amount: "))
        if amount < 0:
            print("Enter the amount in positive values")
            return
        
    except ValueError:
        print("Enter a valid amount")
        return

    category = input("Enter the category: ").lower().strip()

    expenses.append({

        "id" : expense_id,
        "title" : title,
        "amount" : amount,
        "category" : category,
        "date" : str(date),
        "created_at" : datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    save_expense()
    print("Expense added successfully")

def display_expense(expense):
            
            print("ID: " , expense["id"])
            print("Date: " , expense["date"])
            print("Title: ", expense["title"])
            print("Amount: ", expense["amount"])
            print("Category: ", expense["category"])
            print("Created_at: ",expense.get("created_at", "N/A"))
            print("Updated_at" ,expense.get("updated_at", "N/A"))
            print("-" * 20)

def view_expense():

    if not expenses:
        print("No expense record")
    else:
        print("==== Expense details =====\n")
        for expense in expenses:
            display_expense(expense)

def find_expense_by_id(expense_id):
    for expense in expenses:
        if expense["id"] == expense_id:
            return expense
    return None

        
           
def search_expense_by_id():
    try:
        expense_id = int(input("Enter the id: "))
        expense = find_expense_by_id(expense_id)
        if expense:
            display_expense(expense)
        else:
            print("No expense found")

    except ValueError:
        print("Enter a valid expense id")
    


def search_expense_by_category():
            
        expense_category = input("Enter your category: ").lower().strip()
        found = False
        for expense in expenses:
            if expense["category"] == expense_category:
                display_expense(expense)
                found = True
        if not found:
            print("Expense category not found")
            return
                
        

def search_expense_by_title():
          
        expense_title = input("Enter your title: ").title().strip()
        found = False
        for expense in expenses:
            if expense["title"] == expense_title:
                display_expense(expense)
                found = True
        if not found:
            print("Expense title not found")
            return
                
def search_expense_by_date():
          
        expense_date =input("Enter the date in the format yyyy-mm-dd: ")

        try:
            date =datetime.strptime(expense_date,"%Y-%m-%d").date()
            found = False
            for expense in expenses:
                if expense["date"] == str(date):
                    display_expense(expense)
                    found = True
            if not found:
                print("Expense not found")
                return

        except ValueError:
            print("Invalid date")
            return
        

def update_expense():
    try:
        expense_id = int(input("Enter the id: "))
        expense = find_expense_by_id(expense_id)
        if expense:
            new_amount = float(input("Enter the amount: "))
            if new_amount < 0:
                print("Amount must be positive")
                return
            expense["amount"] = new_amount
            expense["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            save_expense()
            print("Expense updated successfully")
        else:
            print("Expense not found")
    except ValueError:
        print("Enter a valid id")
        return

def delete_expense():
    try:
        expense_id = int(input("Enter the id: "))
        expense = find_expense_by_id(expense_id)
        if expense:
            expenses.remove(expense)
            save_expense()
            print("Expense deleted successfully")
            return
        else:
            print("Expense not found")

    except ValueError:
        print("Enter a valid expense id")
        return

def category_summary():
    category_total ={}
    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]
        category_total[category] = category_total.get(category,0) + amount
    return category_total
    

    
def get_statistics():
        if not expenses:
            print("No records to calculate statistics")
            return
        else:
            total_expenses = sum(expense["amount"] for expense in expenses)
            average_expense = total_expenses / len(expenses)
            highest_expense = max(expense["amount"] for expense in expenses)
            lowest_expense =  min(expense['amount'] for expense in expenses)
            total_categories = len(category_summary())
            return {
                "total_expenses": total_expenses,
                "average_expense": average_expense,
                "highest_expense" : highest_expense,
                "lowest_expense" : lowest_expense,
                "total_categories" :total_categories
            }

def statistics():
    if not expenses:
        print("No records found")
        return
    else:
        stats = get_statistics()
        category_sum = category_summary()
        print(f"Total_expenses:  {stats['total_expenses']}")
        print(f"Average_expense:  {stats['average_expense']:.2f}")
        print(f"Highest_expense:  {stats['highest_expense']}")
        print(f"Lowest_expense:  {stats['lowest_expense']}")
        print(f"total_categories:  {stats["total_categories"]}","\n")

        print("==== Category wise summary ====")
        for category,totals in category_sum.items():
            
            print(f"{category} : {totals}")

def export_expense():
    if not expenses:
        print("No expense to print")
        return

    stats = get_statistics()
    category_sum = category_summary()

    
    with open("expense.txt" , "w") as file:
        file.write("==== Expense data ====")
        file.write("\n\n")
        file.write(f"Total_expenses: {stats['total_expenses']}\n")
        file.write(f"Average_expense { stats['average_expense']:.2f}\n")
        file.write(f"Highest_expense {stats['highest_expense']}\n")
        file.write(f"Lowest_expense {stats['lowest_expense']}\n")
        file.write(f"Total_categories: {stats['total_categories']}\n")
        file.write('-' * 20 +'\n')

        for expense in expenses:
            file.write(f"ID : {expense['id']}\n")
            file.write(f"Date : {expense['date']}\n")
            file.write(f"title : {expense['title']}\n")
            file.write(f"Amount : {expense['amount']}\n")
            file.write(f"Category : {expense['category']}\n")
            file.write('-' * 20 +'\n')
        file.write("==== Category wise summary ====\n")
        for category,totals in category_sum.items():
            
            file.write(f"{category} : {totals}\n")
    print("Expense report exported successfully")   
load_expense()

while True:

    print("1. Add expense")
    print("2. View expense")
    print("3. Search by ID")
    print("4. Search by category")
    print("5. Search by title")
    print("6. Search by date")
    print("7. Update expense")
    print("8. Delete expense")
    print("9. Statistics")
    print("10. Export data")
    print("11. Exit")
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Enter a valid number")
        continue
    
    if choice == 1:
        add_expense()
    elif choice == 2:
        view_expense()
    elif choice == 3:
        search_expense_by_id()
    elif choice == 4:
        search_expense_by_category()
    elif choice == 5:
        search_expense_by_title()
    elif choice == 6:
        search_expense_by_date()

    elif choice == 7:
        update_expense()
    elif choice == 8:
        delete_expense()
    elif choice == 9:
        statistics()
    elif choice == 10:
        export_expense()
    elif choice == 11:
        print("Program closed")
        break
    else:
        print("Invalid choice")
