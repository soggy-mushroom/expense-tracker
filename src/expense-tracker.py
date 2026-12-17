import datetime
import itertools 
import json
import os

FILE_NAME = 'expenses.json'
id = itertools.count(1)

def load_expenses():
  if not os.path.exists(FILE_NAME):
    return []
  with open(FILE_NAME, "r") as file:
    return json.load(file)
  
def save_expenses(expenses):
    with open('expenses.json', 'w') as file:
      json.dump(expenses, file)
    
def add_expense(description, amount):
  expenses = load_expenses()
  expense_id = next(id)
  
  expense = {
    'Id': expense_id,
    'Date': datetime.datetime.now().strftime("%Y-%m-%d"),
    'Description': description,
    'Amount': amount
  }
  
  expenses.append(expense)
  save_expenses(expenses)
  
  print('Expense added successfully (ID: {})'.format(expense_id))

def delete_expense(id):
  expenses = load_expenses()
  
  for expense in expenses:
    if expense['Id'] == id:
      expenses.remove(expense)
  
  save_expenses(expenses)
  print('Expense deleted successfully')
  
def summarise_expenses():
  expenses = load_expenses()
  money_spent = []
  
  for expense in expenses:
    money_spent.append(expense['Amount'])
    
  total_expenses = sum(money_spent)
  print('Total expenses: £{}'.format(total_expenses))
  

summarise_expenses()