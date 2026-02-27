class Car:
    """
    Task 1
    - Define a class named Car with attributes: make, model, year
    - Initialize these attributes in the __init__ method
    - Add a method named describe_car() that prints information about the car as "Year Make Model"
    """
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def describe_car(self):
        print(f'Year: {self.year}, Make: {self.make}, Model: {self.model}')



# Task 2
# Create an instance of the Car class with the following attributes and call describe_car method:
if __name__ == "__main__":
    # - Make: Toyota, Model: Corolla, Year: 2020
    #init the Car class with the attributes
    myCar = Car("Toyota", "Corolla", "2020")
    #should print Year: 2020, Make: Toyota, Model: Corolla
    myCar.describe_car()
