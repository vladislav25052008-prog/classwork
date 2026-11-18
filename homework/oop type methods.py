
class Car:

    total_cars = 0

    def __init__(self, brand, model, mileage = 0):
        self.brand = brand
        self.model = model
        self.__mileage = mileage if mileage >= 0 else 0
        Car.total_cars += 1

    def show_info(self):
        print(f" brand: {self.brand} model: {self.model} mileage: {self.__mileage} km")


    def drive(self,km):
        if Car.validate_mileage(km):
            self.__mileage += km
            print(f"{self.brand} {self.model} drives {km} km")
        else:
            print("error, km might be greater than 0 km")


    @property
    def mileage(self):
        return self.__mileage


    @staticmethod
    def validate_mileage(km):
        return isinstance(km,(int,float)) and km >= 0


    @classmethod
    def show_total_cars(cls):
        print(f" total cars: {Car.total_cars}")

    @classmethod
    def from_string(cls, text):
        brand, model, mileage = [part.strip() for part in text.split(",")]
        return cls(brand, model, int(mileage))



if __name__ == "__main__":
    car1 = Car("BMW", 320)
    car2 = Car("Toyota", "Land Cruiser 200")


    car1.drive(150)
    car1.show_info()
    car2.drive(100)
    car2.show_info()

    print(f"mileage {car1.brand} through property: {car1.mileage} km")
    print(f"mileage {car2.brand} through property: {car2.mileage} km")

    Car.show_total_cars()



km_per_cent = 5

class ElectricCar(Car):


    def __init__(self, brand, model, battery = 100):
        super().__init__(brand, model)

        self.battery = max(0,min(100,battery))

    def charge(self, amount):
        if amount <= 0:
            print("charge cannot be less than 0")
            return
        old = self.battery
        self.battery = min(100, self.battery + amount)
        print(f"charged {amount}%: {old}% to {self.battery}")

    def max_distance(self):
        return self.battery * km_per_cent

    def drive(self, km):
        if not Car.validate_mileage(km):
            print("error, km might be greater than 0 km")
            return
        if km > self.max_distance():
            print(f"not enough charge with {self.battery}% to drive"
                  f"max distance {self.max_distance()} km to keep drive need {km} km")
            return

        super().drive(km)
        used = int(km_per_cent // km)
        if km % km_per_cent != 0:
            used += 1
        self.battery = max(0, self.battery - used)
        print(f"used {used}%.   left {self.battery}% to drive")


    def show_info(self):
        super().show_info()
        print(f"battery capacity: {self.battery}")


# 1st results
if __name__ == "__main__":
    car1 = Car("BMW", 320)
    car2 = Car("Toyota", "Land Cruiser 200")


    car1.drive(150)
    car1.show_info()
    car2.drive(100)
    car2.show_info()

    print(f"mileage {car1.brand} through property: {car1.mileage} km")
    print(f"mileage {car2.brand} through property: {car2.mileage} km")

    Car.show_total_cars()

# 2nd results
if __name__ == "__main__":
    tesla = ElectricCar("Tesla", "Model 3", 60)
    tesla.charge(30)
    tesla.show_info()
    tesla.charge(50)
    tesla.show_info()
    print("charge didn't limit 100%:", tesla.battery <= 100)

# 3rd result
if __name__ == "__main__":
    car1 = Car("Toyota", "Camry")
    car2 = Car("BMW", "X5")

    car1.drive(150)

    car1.show_info()
    car2.show_info()

    print(f"mileage {car1.brand} through property: {car1.mileage} км")

    Car.show_total_cars()
    print()
    car3 = Car.from_string("BMW,320,50000")
    car3.show_info()
    Car.show_total_cars()


# 4th optinal
print()
leaf = ElectricCar("Nissan", "Leaf", 20)
print(f"Заряд {leaf.battery}% → максимум {leaf.max_distance()} км")

leaf.drive(120)
leaf.drive(100)
leaf.drive(1)
leaf.show_info()