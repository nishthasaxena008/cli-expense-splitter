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
        