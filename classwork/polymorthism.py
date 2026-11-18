from unittest.mock import sentinel


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __add__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return Point(self.x - other.x, self.y - other.y)

    def __truediv__(self, other):
        if not isinstance(other, (int, float)):
            return NotImplemented
        if other == 0:
            raise ValueError(" can't divide by zero")
        return Point(self.x / other, self.y / other)




p1 = Point(1,10 )
p2 = Point(3, 4)

print(p1 + p2)
print(p1 - p2)
print(p2 / 2)



class Product:
    def __init__(self, name,price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - {self.price}"

    def __eq__(self, other: object, /) -> bool:
        if not isinstance(other, Product):
            return NotImplemented
        return self.price == other.price

    def __ne__(self, other: object, /) -> bool:
        if not isinstance(other, Product):
            return NotImplemented
        return self.price != other.price

    def __lt__(self, other: object, /) -> bool:
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price

    def __le__(self, other: object, /) -> bool:
        if not isinstance(other, Product):
            return NotImplemented
        return self.price <= other.price

    def __ge__(self, other: object, /) -> bool:
        if not isinstance(other, Product):
            return NotImplemented
        return self.price >= other.price

    def __gt__(self, other: object, /) -> bool:
        if not isinstance(other, Product):
            return NotImplemented
        return self.price > other.price





phone = Product("Phone", 100)
print(phone)
laptop = Product("Laptop", 200)
print(laptop)
print(phone < laptop)
print(laptop > phone)
print(laptop <= phone)
print(laptop >= phone)
print(laptop == phone)
print(laptop != phone)





class ShoppingCart:
    def __init__(self):
        self.products = []

    def __bool__(self):
        return len(self.products) > 0




cart = ShoppingCart()
if cart:
    print("products added")
else:
    print("cart is empty")






