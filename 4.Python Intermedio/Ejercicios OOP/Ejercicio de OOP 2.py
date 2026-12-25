class Person():
	def __init__(self, name):
		self.name = name


class Bus:
    
    def __init__(self,max_passengers):
        self.max_passengers = max_passengers
        self.passengers = []

    def add_passenger(self, person):
        if not isinstance(person, Person):
            raise TypeError("The passenger must be an instance of Person")
        
        if len(self.passengers) < self.max_passengers:
            self.passengers.append(person)
        else:
            print(f"no puede ingresar, ya el bus alcanzo su maximo de {self.max_passengers} pasajeros")

    def remove_passenger(self,person):
        if person in self.passengers:
            self.passengers.remove(person)
        else:
            print("Passenger is not in the bus")

def main():
    person1 = Person("Daniel")
    person2 = Person("Carlos")
    person3 = Person("Maria")
    person4 = Person("Pedro")

    my_bus = Bus(3)

    try:
        my_bus.add_passenger(person1)
        my_bus.add_passenger(person2)
        my_bus.add_passenger(person3)
        my_bus.add_passenger(person4)

        my_bus.remove_passenger(person2)

        my_bus.add_passenger(person4)

    except TypeError as error:
        print(f"Error: {error}")

    else:
        for passenger in my_bus.passengers:
            print(passenger.name)


if __name__ == "__main__":
    main()