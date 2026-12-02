balance = 1000
Transactions = []

Menu = ("Menu: \n 1. Check Balance\n 2. Income\n 3. Withdraw\n 4. History\n 5. End\n")
print(Menu)
      
while True:
      usr_input = input("\n Select menue option number: ")
      try:
          usr = int(usr_input)
      except ValueError:
          print("\n Please choose a number from the menu!")
          continue
          
      if usr < 1 or usr > 5:
          print("\n Please choose a number from the menu!")
      
      if usr == 1:
          print(f"\n Balance: K{balance}")
          
      elif usr == 2:
          income = input("\n Name of the source of income: ")
          income_amt = int(input("\n How much are you depositing: "))
          balance += income_amt
          print(f"\n New Balance: K{balance}")
          Transactions.append(f"\n {income}: +K{income_amt}")
          
      elif usr == 3:
           expense = input("\n Name of the expense: ")
           expense_amt = int(input("\n How much are you removing: "))
           balance -= expense_amt
           print(f"\n New Balance: K{balance}")
           Transactions.append(f"\n {expense}: -K{expense_amt}")
           
      elif usr == 4:
            print("\n ".join(Transactions))
            print(f"\n Your Balance: K{balance}")
            
      elif usr == 5:
          print("\n Thank You, Have a nice day!")
          break
