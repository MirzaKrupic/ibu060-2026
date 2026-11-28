from shop import prices
from shop.labels import price_label

total = prices.with_tax(50)
print(price_label("Backpack", total))
