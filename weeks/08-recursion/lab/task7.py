def to_binary(n):
    if n < 2:
        return str(n)
    return to_binary(n // 2) + str(n % 2)


n = int(input("Number: "))
print("Binary:", to_binary(n))
