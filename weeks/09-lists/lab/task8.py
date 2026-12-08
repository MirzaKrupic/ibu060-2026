students = []
for s in range(2):
    marks = []
    for t in range(3):
        marks.append(int(input("Mark: ")))
    students.append(marks)
for s in range(2):
    print("Student", s + 1, "total:", sum(students[s]))
