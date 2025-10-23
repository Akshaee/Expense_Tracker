from datetime import datetime

class ExpenseTracker:
  def __init__(self):
    self.expenses = []
  
  def add_Expense(self):
      while True:
        try:
          date_raw = input('Enter the Date (dd-mm-yyyy): ').strip() #User enter the date without any space or anything, The function () automatically makes the space
          date = tracker.date_slice(date_raw)
          break
        except ValueError:
          print("Invalid date, Use DDMMYYYY format. eg: 22102025")
      
      category = input('\nEnter the category of expense: ')
      amount = float(input('\nEnter expense amount: '))
      description = input('\nEnter the Description on current expense: ')
      self.expenses.append({
        "date": date,
        "category": category,
        "amount": amount,
        "description": description
      })
      print("Expense added Successfully!")

  def view_Expense(self):
    if not self.expenses:
      print("please add your expenses")
      return
    print("_____All Expense_____")
    for expense in self.expenses:
      print(f"\nDate: {expense['date']}, Amount: {expense['amount']}, Category: {expense['category']}, Description: {expense['description']}")
  
  def total_expense(self):
    if not self.expenses:
      print("Please add your expenses")
      return
    total = sum(expense['amount'] for expense in self.expenses)
    print(f"\nTotal expenses: {total:.2f}")
    
  def date_slice(self, s: str) -> str: 
    """Convert user input date from DDMMYYYY → DD/MM/YYYY"""
    return datetime.strptime(s, "%d%m%Y").strftime("%d/%m/%Y")

if __name__ == "__main__":
  tracker = ExpenseTracker()  

while True:
  print("\nExpence tracking menu")
  print('1. Add expenses')
  print("2. view expenses")
  print("3. Total expenses")
  print("4. Exit")
  
  while True:
    try:
      choice = int(input("\nEnter your choice:- "))
      break
    except ValueError:
      print("Invalid input! Please enter the number corresponding to the menu options.")
  
  print(f"Selected choice is {choice}")
  
  if choice == 1:
    tracker.add_Expense()
  elif choice == 2:
    tracker.view_Expense()
  elif choice == 3:
    tracker.total_expense()
  elif choice == 4:
    print("Expense track exited")
    break
  else:
    print(f"{choice} is an invalid input")