def rectangle_facts(width, height):
    area = width * height
    perimeter = 2 * (width + height)
    return area, perimeter


width = int(input("Width: "))
height = int(input("Height: "))
area, perimeter = rectangle_facts(width, height)
print("Area:", area)
print("Perimeter:", perimeter)
