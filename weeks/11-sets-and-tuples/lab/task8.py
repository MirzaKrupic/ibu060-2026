count = int(input("Students: "))
students = []
for i in range(count):
    name = input("Name: ")
    mark = int(input("Mark: "))
    students.append((name, mark))

best_name, best_mark = students[0]
for name, mark in students:
    if mark > best_mark:
        best_name, best_mark = name, mark
print("Best:", best_name, best_mark)
