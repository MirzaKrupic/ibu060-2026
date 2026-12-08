temps = []
for day in range(5):
    temps.append(int(input("Temperature: ")))
print("Lowest:", min(temps))
print("Highest:", max(temps))
print("Range:", max(temps) - min(temps))
