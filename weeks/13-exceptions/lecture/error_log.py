try:
    value = int("12a")
except ValueError as error:
    with open("errors.log", "a") as log:
        log.write("ValueError: " + str(error) + "\n")
    print("Something went wrong, details saved")
