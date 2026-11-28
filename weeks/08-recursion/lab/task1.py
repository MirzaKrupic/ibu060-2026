def say_hello(times):
    if times > 0:
        print("Hello!")
        say_hello(times - 1)


times = int(input("Times: "))
say_hello(times)
