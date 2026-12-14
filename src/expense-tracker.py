import datetime

expenses = []


def add_expense(description, amount, id=0):
  id += 1
  
  expense = {
    "Id": id,
    "Date": datetime.datetime.now().strftime("%Y-%m-%d"),
    "Description": description,
    "Amount": amount
  }
 
  expenses.append(expense)
  
  print('Expense added successfully')
  print(expenses)
  
add_expense("Dinner", 50)
add_expense("Lunch", 20)