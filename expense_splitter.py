while True :
   text = input("Enter names, separated by commas: ")
   names = text.split(",")
   clean_names = []
   for word in names:
       if word.strip() != "":
        clean_names.append(word.strip().title())
   if len(clean_names) >= 2:
     break 
   else:
     print("enter atleast 2 values")
print(clean_names)
paid = {}
for name in clean_names:
    while True:
             try:
                 money_paid = float(input(f"enter the amount {name} paid :"))
                 break
             except ValueError:
                 print("enter a numeric value")
    paid[name] = money_paid
print(paid)
total = sum(paid.values())
share = total / len(clean_names) 
print(f"the total amount is {total:.2f} ")
print(f"shared amount per person is {share:.2f} ") 
balances = {}
for each_name in clean_names:
    balance = paid[each_name] - share
    balances[each_name] = balance
    if balance > 0 :
        print(f"{each_name} gets back Rs {balance:.2f}")
    elif balance < 0 :
        print(f"{each_name} owes Rs {-balance:.2f}")
    else:
        print(f"{each_name} is settled")