def read_level(text):
    try:
        return int(text)
    except ValueError:
        return 1
    finally:
        print("checked")


print(read_level("7"))
print(read_level("x"))
