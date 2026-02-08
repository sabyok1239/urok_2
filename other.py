class Human:
    def __init__(self, name):
        self.name = name


class Auto:
    def __init__(self, brand):
        self.brand = brand
        self.passengers = []

    def add_passenger(self,*args):
        for passenger in args:
            self.passengers.append(passenger)

    def print_passengers_names(self):
        if self.passengers:
            print(f"Names of {self.brand} passengers:")
            for passenger in self.passengers:
                print(passenger.name)
        else:
            print(f"There are no passengers in {self.brand}")

Max = Human("Max")
Mila = Human("Mila")
Oksana = Human("Oksana")
Oleksandr_I = Human("Oleksandr_I")
Oleksandr_II = Human("Oleksandr_II")
Kyrylo = Human ("Kyrylo")
Alina = Human ("Alina")

car = Auto("Horse")

car.add_passenger(Max, Mila, Oksana, Oleksandr_I, Oleksandr_II, Kyrylo, Alina )
car.print_passengers_names()
