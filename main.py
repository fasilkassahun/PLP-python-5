class Superhero:
    def __init__(self, name, power, city, suit_color):
        self.name = name
        self.power = power
        self.city = city
        self.__suit_color = suit_color  
        self.health = 100 

    def use_power(self):
        return f"{self.name} uses {self.power}!"

    def take_damage(self, damage):
        self.health -= damage
        if self.health <= 0:
            return f"{self.name} has been defeated!"
        else:
            return f"{self.name} took {damage} damage. Health left: {self.health}"


class FlyingSuperhero(Superhero):
    def __init__(self, name, city, flight_speed):
        super().__init__(name, "Flight", city, "blue") 
        self.flight_speed = flight_speed

    def use_power(self):
        return f"{self.name} soars through the sky at {self.flight_speed} mph!"

    def super_sonic_flight(self):
        return f"{self.name} engages super-sonic flight! 🌩️"



class Vehicle:
    def move(self):
        pass  


class Car(Vehicle):
    def move(self):
        return " The car is driving on the road."


class Plane(Vehicle):
    def move(self):
        return " The plane is flying in the sky."


class Boat(Vehicle):
    def move(self):
        return " The boat is sailing on the water."


class Bicycle(Vehicle):
    def move(self):
        return " The bicycle is pedaling down the path."




def main():

    hero1 = Superhero("Iron Spark", "Tech Genius", "New York", "red-gold")
    print(hero1)
    print(hero1.use_power())
    print()

    hero2 = FlyingSuperhero("SkyRider", "Metropolis", 700)
    print(hero2)
    print(hero2.use_power()) 
    print()

    vehicles = [Car(), Plane(), Boat(), Bicycle()]

    for vehicle in vehicles:
        print(vehicle.move())


# Run the demo
if __name__ == "__main__":
    main()