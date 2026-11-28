TAX_RATE = 0.10


def with_tax(price):
    return round(price * (1 + TAX_RATE), 2)
