import csv
while True :
   text = input("Enter names, separated by commas: ")
   names = text.split(",")
   clean_names = []
   for word in names:
       if word.strip() != "" and word.strip().title() not in clean_names :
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
                if money_paid >= 0:
                    break
                print("amount cannot be negative")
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
    balance = round(paid[each_name] - share, 2)
    balances[each_name] = balance
    if balance > 0 :
        print(f"{each_name} gets back Rs {balance:.2f}")
    elif balance < 0 :
        print(f"{each_name} owes Rs {-balance:.2f}")
    else:
        print(f"{each_name} is settled")

debtors = []
creditors = []
for person,amount in balances.items():
    if amount < 0:
        debtors.append([person,-amount])
    elif amount > 0:
        creditors.append([person,amount])

while debtors and creditors:      
    debtor = debtors[0]         
    creditor = creditors[0]
    amount = min(debtor[1],creditor[1])
    print(f"{debtor[0]} pays {creditor[0]} Rs {amount:.2f}")
    debtor[1] -= amount
    creditor[1] -= amount

    if debtor[1] < 0.01:          
        debtors.pop(0)            
    if creditor[1] < 0.01:          
        creditors.pop(0) 

with open("summary.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name","Paid", "Share","Balance"])
    for person in clean_names:
        writer.writerow([person,paid[person],round(share,2),balances[person]])
print("Saved to summary.csv")

    