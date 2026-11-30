expenses = []
item = input("Amount or done: ")
while item != "done":
    expenses.append(int(item))
    item = input("Amount or done: ")
print(len(expenses), "expenses")
print("Total:", sum(expenses))
