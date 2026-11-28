from gradebook import scores
from gradebook.report import grade_line

name = input("Name: ")
a = int(input("Mark 1: "))
b = int(input("Mark 2: "))
c = int(input("Mark 3: "))
print("Average:", round(scores.average(a, b, c), 1))
print("Best:", scores.best(a, b, c))
print(grade_line(name, a, b, c))
