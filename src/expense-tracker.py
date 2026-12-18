from datetime import date, datetime
import pandas as pd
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
    'ID': expense_id,
    'Date': date.today(),
    'Description': description,
    'Amount': amount
  }
  
  expenses.append(expense)
  save_expenses(expenses)
  
  print('Expense added successfully (ID: {})'.format(expense_id))

def delete_expense(id):
  expenses = load_expenses()
  
  for expense in expenses:
    if expense['ID'] == id:
      expenses.remove(expense)
  
  save_expenses(expenses)
  print('Expense deleted successfully')
  
def summarise_expenses(month=None):
  expenses = load_expenses()
  money_spent = []
  
  for expense in expenses:
    if month is None:
      money_spent.append(expense['Amount'])
    else:
      if month == datetime.fromisoformat(expense['Date']).month:
        money_spent.append(expense['Amount'])
        
  total_expenses = sum(money_spent)
  print('Total expenses: £{}'.format(total_expenses))
  
def list_expenses():
  expenses = load_expenses()
  
  df = pd.DataFrame(expenses)
  
  print(df.to_string(index=False))

list_expenses()