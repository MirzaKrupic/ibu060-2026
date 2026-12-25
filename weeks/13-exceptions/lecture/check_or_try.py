prices = {"tea": 2, "cake": 5}

if "milk" in prices:
    print(prices["milk"])
else:
    print("No milk")

try:
    print(prices["milk"])
except KeyError:
    print("No milk")
