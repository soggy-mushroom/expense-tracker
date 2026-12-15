import datetime
import itertools 

expenses = []
id = itertools.count(1)

def add_expense(description, amount):
  expense = {
    "Id": next(id),
    "Date": datetime.datetime.now().strftime("%Y-%m-%d"),
    "Description": description,
    "Amount": amount
  }
 
  expenses.append(expense)
  
  print('Expense added successfully')
  print(expenses)
  
add_expense("Dinner", 50)
add_expense("Lunch", 20)
