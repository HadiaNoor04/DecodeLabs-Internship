total=0
print("Expense Tracker")
print("Type done to stop")

while True:
   expense = input("Enter amount: ")
   if expense == "done":
    break
   try:
      amount = float(expense)
      total= total+amount
      print("Total amount: ",total)
   except: 
      print("Invalid amount, Try again")
      
      
print("Total Spent: ",total)