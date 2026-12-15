import datetime
import itertools 

expenses = []
id = itertools.count(1)

def add_expense(description, amount):
  expense_id = next(id)
  expense = {
    "Id": expense_id,
    "Date": datetime.datetime.now().strftime("%Y-%m-%d"),
    "Description": description,
    "Amount": amount
  }
 
  expenses.append(expense)
  
  print('Expense added successfully (ID: {})'.format(expense_id))

  
add_expense("Dinner", 50)
add_expense("Lunch", 20)
