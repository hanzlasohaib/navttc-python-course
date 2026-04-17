'''4. Vehicle Rental System

Build a simple vehicle rental system.

Requirements:

Base class Vehicle → attributes: brand, model, rental_price

Subclass Car → extra attribute: seats

Subclass Bike → extra attribute: cc (engine power)

Method calculate_rent(days) → returns total rent (days × rental_price)

Goal:
Ask the user which vehicle they want to rent, and calculate total rent for given days.'''

class Vehicle:
    def __init__(self, brand, model, rental_price):
        self.brand = brand
        self.model = model
        self.rental_price = rental_price

    def calculate_rent(self, days):
        return days * self.rental_price
    
class Car(Vehicle):
    def __init__(self, brand, model, rental_price, seats):
        super().__init__(brand, model, rental_price)
        self.seats = seats

class Bike(Vehicle):
    def __init__(self, brand, model, rental_price, cc):
        super().__init__(brand, model, rental_price)
        self.cc = cc
def main():
    print("Welcome to the Vehicle Rental System")
    vehicle_type = input("Do you want to rent a Car or a Bike? ").strip().lower()
    
    if vehicle_type == 'car':
        brand = input("Enter car brand: ")
        model = input("Enter car model: ")
        rental_price = float(input("Enter rental price per day: "))
        seats = int(input("Enter number of seats: "))
        vehicle = Car(brand, model, rental_price, seats)
    elif vehicle_type == 'bike':
        brand = input("Enter bike brand: ")
        model = input("Enter bike model: ")
        rental_price = float(input("Enter rental price per day: "))
        cc = int(input("Enter engine power (cc): "))
        vehicle = Bike(brand, model, rental_price, cc)
    else:
        print("Invalid vehicle type selected.")
        return
    
    days = int(input("Enter number of days to rent: "))
    total_rent = vehicle.calculate_rent(days)
    print(f"The total rent for the {vehicle_type} is: ${total_rent:.2f}")
if __name__ == "__main__":
    main()
