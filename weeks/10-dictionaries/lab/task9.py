marks = {}

for i in range(4):
    name = input("Name: ")
    mark = int(input("Mark: "))
    marks[name] = mark

best_name = ""
best_mark = -1
for name, mark in marks.items():
    if mark > best_mark:
        best_name = name
        best_mark = mark
print("Best:", best_name, best_mark)
