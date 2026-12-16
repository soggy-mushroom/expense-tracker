import datetime
import itertools 
import json
    
expenses = []
id = itertools.count(1)

def save_expenses():
    with open('expenses.json', mode='w', encoding='utf-8') as write_file:
      json.dump(expenses, write_file)
    
def add_expense(description, amount):
  expense_id = next(id)
  
  expense = {
    'Id': expense_id,
    'Date': datetime.datetime.now().strftime("%Y-%m-%d"),
    'Description': description,
    'Amount': amount
  }
 
  expenses.append(expense)
  save_expenses()
  
  print('Expense added successfully (ID: {})'.format(expense_id))

  
add_expense("Dinner", 50)
add_expense("Lunch", 20)
