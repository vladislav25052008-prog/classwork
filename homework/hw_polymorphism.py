# 1
class Airplane:
    def __init__(self, model: str, plane_type: str, max_passengers: int, passengers: int = 0):
        if max_passengers < 0:
            raise ValueError("max passengers can't be negative")
        self.model = model
        self.plane_type = plane_type
        self.max_passengers = max_passengers
        self.passengers = 0
        self._set_passengers(passengers)


    def _set_passengers(self, value: int):
        if value < 0:
            raise ValueError("number of passengers can't be negative")
        if value > self.max_passengers:
            raise ValueError(f"overreached seats ({self.max_passengers})")
        self.passengers = value

    def _copy(self):
        return Airplane(self.model, self.plane_type, self.max_passengers, self.passengers)

    @staticmethod
    def _check_int(value):
        if not isinstance(value, int):
            raise TypeError("number of passengers might be positive")


    def __eq__(self, other):
        if not isinstance(other, Airplane):
            return NotImplemented
        return self.plane_type == other.plane_type

    def __ne__(self, other):
        result = self.__eq__(other)
        return result if result is NotImplemented else not result

    __hash__ = None


    def __add__(self, count: int):
        self._check_int(count)
        new_plane = self._copy()
        new_plane._set_passengers(self.passengers + count)
        return new_plane

    def __radd__(self, count: int):
        return self.__add__(count)

    def __sub__(self, count: int):
        self._check_int(count)
        new_plane = self._copy()
        new_plane._set_passengers(self.passengers - count)
        return new_plane

    def __iadd__(self, count: int):
        self._check_int(count)
        self._set_passengers(self.passengers + count)
        return self

    def __isub__(self, count: int):
        self._check_int(count)
        self._set_passengers(self.passengers - count)
        return self

    def __gt__(self, other):
        if not isinstance(other, Airplane):
            return NotImplemented
        return self.max_passengers > other.max_passengers

    def __lt__(self, other):
        if not isinstance(other, Airplane):
            return NotImplemented
        return self.max_passengers < other.max_passengers

    def __ge__(self, other):
        if not isinstance(other, Airplane):
            return NotImplemented
        return self.max_passengers >= other.max_passengers

    def __le__(self, other):
        if not isinstance(other, Airplane):
            return NotImplemented
        return self.max_passengers <= other.max_passengers

    def __str__(self):
        return (f"{self.model} ({self.plane_type}): "
                f"{self.passengers}/{self.max_passengers} passengers")


if __name__ == "__main__":
    boeing = Airplane("Boeing 737", "passenger", 189, 100)
    airbus = Airplane("Airbus A320", "passenger", 180, 50)
    an = Airplane("An-124 Ruslan", "cargo", 88)

    print(boeing)
    print(airbus)
    print(an)

    print("\n---  the level of types = ---")
    print(f"boeing == airbus: {boeing == airbus}")
    print(f"boeing == an:     {boeing == an}")

    print("\n--- passengers (+, -, +=, -=) ---")
    print(f"boeing + 20  -> {boeing + 20}")
    print(f"boeing - 30  -> {boeing - 30}")
    print(f"boeing (didn't change) -> {boeing}")
    boeing += 50
    print(f"boeing += 50 -> {boeing}")
    boeing -= 10
    print(f"boeing -= 10 -> {boeing}")
    try:
        boeing += 1000
    except ValueError as e:
        print(f"boeing += 1000 > error: {e}")

    print("\n---capacity comparisons (>, <, >=, <=) ---")
    print(f"boeing > airbus: {boeing > airbus}")
    print(f"boeing < airbus: {boeing < airbus}")
    print(f"boeing >= An:  {boeing >= an}")
    print(f"An < airbus: {an <= airbus}")


# 2
class Flat:
    def __init__(self, address: str, area: float, price: float, rooms: int = 1):
        if area <= 0:
            raise ValueError("area might be positive")
        if price < 0:
            raise ValueError("price can't be negative")
        self.address = address
        self.area = area      # м²
        self.price = price    # грн
        self.rooms = rooms

    # ---------- ==, != : за площею ----------
    def __eq__(self, other):
        if not isinstance(other, Flat):
            return NotImplemented
        return self.area == other.area

    def __ne__(self, other):
        if not isinstance(other, Flat):
            return NotImplemented
        return self.area != other.area

    __hash__ = None

    # ---------- >, <, >=, <= : за ціною ----------
    def __gt__(self, other):
        if not isinstance(other, Flat):
            return NotImplemented
        return self.price > other.price

    def __lt__(self, other):
        if not isinstance(other, Flat):
            return NotImplemented
        return self.price < other.price

    def __ge__(self, other):
        if not isinstance(other, Flat):
            return NotImplemented
        return self.price >= other.price

    def __le__(self, other):
        if not isinstance(other, Flat):
            return NotImplemented
        return self.price <= other.price

    def __str__(self):
        price = f"{self.price:,.0f}".replace(",", " ")
        return f"{self.address}: {self.rooms}-rooms, {self.area} m2, {price} uah"


if __name__ == "__main__":
    f1 = Flat("Khreshyatyk st. 10", 54.5, 3_200_000, 2)
    f2 = Flat("Shevtchenko st. 1/5", 54.5, 2_700_000, 2)
    f3 = Flat("Peremohy ave. 25", 72.0, 3_200_000, 3)

    for f in (f1, f2, f3):
        print(f)

    print("\n--- Area (==, !=) ---")
    print(f"f1 == f2: {f1 == f2}")
    print(f"f1 != f3: {f1 != f3}")
    print(f"f1 == f3: {f1 == f3}")

    print("\n--- price (>, <, >=, <=) ---")
    print(f"f1 >  f2: {f1 > f2}")
    print(f"f1 <  f2: {f1 < f2}")
    print(f"f1 >= f3: {f1 >= f3}")
    print(f"f2 <= f3: {f2 <= f3}")

    print("\nThe cheapest flat:", min(f1, f2, f3))


# 3