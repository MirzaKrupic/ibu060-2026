marks = {}

name = input("Name: ")
while name != "done":
    mark = int(input("Mark: "))
    if name not in marks:
        marks[name] = []
    marks[name].append(mark)
    name = input("Name: ")

best_name = ""
best_average = 0
for name in marks:
    average = sum(marks[name]) / len(marks[name])
    print(name, average)
    if average > best_average:
        best_name = name
        best_average = average

print("Best:", best_name)
