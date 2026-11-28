# class User:
#     def __init__(self, name, age)
#         self.name = name
#         self.age = age
#
#
#
# user = User("Bob", "19")
# print(user.name)
# print(user.age)
# print(user.__dict__)
# user.email = "email.gmail.com"
# user.name = "qwerty"
#
# # print(user.__dict__)
#
#
# class Worker(User):
#     __slots__ = ("salary",)
#     def __init__(self, name, age, email):
#         super().__init__(name, age)
#         self.salary = email
#
#
# worker = Worker(name="", age=20, email="")



# class GameCharacter:
#     __slots__ = ("name", "health", "level")
#
#     def __init__(self, name, health = 100, level = 1):
#         self.name = name
#         self.health = health
#         self.level = level
#
#
# hero = GameCharacter("Arthas", health=100, level=10)
# hero.health -= 30
# print("after attack,", hero)
#
# try:
#     hero.weapon = "sword"
# except AttributeError as e:
#     print("error", e)
#
# print("have __dict__?", hasattr(hero, "__dict__"))

from dataclasses import dataclass

# @dataclass
# class Product:
#     name: str
#     price: float
#     quantity: int
#
#     def __post_init__(self):
#         if self.price <= 0:
#             raise ValueError("price is not positive")
#         if self.quantity <= 0:
#             raise ValueError("quantity is not positive")
#
#
#
# pr1 = Product(name="peper", price=5.00, quantity=3)
# pr2 = Product(name="sword", price=1.00, quantity=2)
# print(pr1)
# print(pr1 == pr2)
#
# @dataclass(slots=True)
# class Point:
#     x: int
#     y: int
#
# point = Point(x=10,y=20)
# print(point)


# from dataclasses import dataclass
#
#
# @dataclass(slots=True)
# class Product:
#     name: str
#     price: float
#     quantity: int
#     category: str
#
#     def __post_init__(self):
#         if self.price < 0:
#             raise ValueError("price cannot be negative")
#         if not isinstance(self.quantity, int) or self.quantity < 0:
#             raise ValueError("quantity must be a non-negative integer")
#
#     def total_price(self) -> float:          # ← отступ на уровне __post_init__
#         return self.price * self.quantity
#
#     def apply_discount(self, percent: float) -> None:   # ← тоже
#         if not 0 <= percent <= 100:
#             raise ValueError("percent is not between 0 and 100")
#         self.price = round(self.price * (1 - percent / 100), 2)
#
#
# products = [
#     Product("laptop", 25000, 3, "electronic"),
#     Product("mouse", 450, 10, "accessories"),
#     Product("monitor", 8000, 2, "electronic"),
# ]
#
# for p in products:
#     print(p, "-> cost:", p.total_price())
#
# products[0].apply_discount(10)
# print("\nafter 10% discount:", products[0], "-> cost:", products[0].total_price())
#
# total = sum(p.total_price() for p in products)
# print(f"\noverall cost of store: {total} uah")
#
#
#
# class CategoryMeta(type):
#     def __new__(cls, name, bases, attrs):
#         if name != "BaseCar":
#             if "category" in attrs:
#                 raise AttributeError("category is already defined")
#         return super().__new__(cls, name, bases, attrs)
#
# class BaseCar(metaclass=CategoryMeta):
#     pass
#
# class SportCar(BaseCar):
#     # category = "sport"
#
# class OffRoadCar(BaseCar):
#     category = "off-road"
#
# print(SportCar.category)
# print(OffRoadCar.category)



from abc import ABC, abstractmethod

class Delivery(ABC):

    def __init__(self, address: str) -> None:
        self.address = address

    @abstractmethod
    def calculate_cost(self,distance: float) -> None:
        pass

    def show_address(self) -> None:
        print(f"delivery address: {self.address}")

    @staticmethod
    def _check_distance(distance: float) -> None:
        if distance < 0:
            raise ValueError("distance must be positive")

class CarDelivery(Delivery):
    RATE = 20
    def calculate_cost(self,distance: float) -> float:
        self._check_distance(distance)
        return distance * self.RATE

class BikeDelivery(Delivery):
    RATE = 10
    def calculate_cost(self, distance: float) -> float:
        self._check_distance(distance)
        return distance * self.RATE

class DroneDelivery(Delivery):
    RATE = 30
    def calculate_cost(self, distance: float) -> float:
        self._check_distance(distance)
        return distance * self.RATE

if __name__ == "__main__":
    deliveries = [
        CarDelivery ("city Kyiv Khreshatyk st,  1"),
        BikeDelivery ("city Lviv Rynok sq,  10"),
        DroneDelivery("city Odesa Dekabrystivska st, 5"),

    ]

distance = 12

for d in deliveries:
    print(f"---{type(d).__name__}---")
    d.show_address()
    print(f"cost for {distance} km : {d.calculate_cost(distance)} uah")


    try:
        Delivery("city Kyiv Khreshatyk st,  1")
    except TypeError as e:
        print(f"error: {e}")





