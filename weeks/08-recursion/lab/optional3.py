def is_power_of_two(n):
    if n == 1:
        return True
    if n % 2 == 1:
        return False
    return is_power_of_two(n // 2)


n = int(input("Number: "))
if is_power_of_two(n):
    print("Yes")
else:
    print("No")
