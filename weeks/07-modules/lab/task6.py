import math

boys = int(input("Boys: "))
girls = int(input("Girls: "))
teams = math.gcd(boys, girls)
print("Teams:", teams)
print("Boys per team:", boys // teams)
print("Girls per team:", girls // teams)
