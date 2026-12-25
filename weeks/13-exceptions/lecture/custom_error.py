class OutOfStockError(Exception):
    pass


def buy(stock, wanted):
    if wanted > stock:
        raise OutOfStockError("Only " + str(stock) + " left")
    return stock - wanted


try:
    buy(3, 5)
except OutOfStockError as error:
    print("Sorry:", error)
