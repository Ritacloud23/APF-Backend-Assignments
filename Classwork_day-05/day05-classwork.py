#==================================
# No 283
#==================================

class Restaurant:

    def __init__(self, restaurant_name, cuisine_type, ):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"Restaurant name: {self.restaurant_name}")
        print(f"Cuisine type: {self.cuisine_type}")

    def open_restaurant(self):
        print(f"{self.restaurant_name} is open.")


restaurant = Restaurant("The Golden Spoon", "Italian")
print(restaurant.restaurant_name)
print(restaurant.cuisine_type)
restaurant.describe_restaurant()
restaurant.open_restaurant()


restaurant1 = Restaurant("The Golden Spoon", "Italian")
restaurant2 = Restaurant("Dragon Palace", "Chinese")
restaurant3 = Restaurant("Mimi's Place", "Nigerian")

restaurant1.describe_restaurant()
restaurant2.describe_restaurant()
restaurant3.describe_restaurant()


class User:

    def __init__(self, first_name, last_name, age, gender, height, genotype):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.gender = gender
        self.height = height
        self.genotype = genotype

    def describe_user(self):
        print(f"First name: {self.first_name}")
        print(f"Last name: {self.last_name}")
        print(f"Age: {self.age}")
        print(f"Gender: {self.gender}")
        print(f"Height: {self.height}")
        print(f"Genotype: {self.genotype}")
        
    def greet_user(self):
        print(f"Hello, {self.first_name} {self.last_name}! {self.age} years old. {self.gender} with {self.height} cm and {self.genotype} genotype.")

user = User("Rita", "Peace", "25.", "Female", 170, "B+")
user.describe_user()
user.greet_user()

         

# ================================
# NO 291
# ================================


class Restaurant:

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        print(f"Restaurant name: {self.restaurant_name}")
        print(f"Cuisine type: {self.cuisine_type}")

    def open_restaurant(self):
        print(f"{self.restaurant_name} is open.")
    
    def set_number_served(self, number):
        self.number_served = number
    
    def increment_number_served(self, number):
        self.number_served += number


restaurant = Restaurant("The Golden Spoon", "Italian")
print(f"Number of customers served: {restaurant.number_served}")

restaurant.number_served = 50
print(f"Number of customers served: {restaurant.number_served}")

restaurant.set_number_served(200)
print(f"New Number of customers served: {restaurant.number_served}")

restaurant.increment_number_served(20)
print(f"Total Number of customers served at the restaurant today: {restaurant.number_served}")



class User:

    def __init__(self, first_name, last_name, age, gender, height, genotype):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.gender = gender
        self.height = height
        self.genotype = genotype
        self.login_attempts = 0

    def describe_user(self):
        print(f"First name: {self.first_name}")
        print(f"Last name: {self.last_name}")
        print(f"Age: {self.age}")
        print(f"Gender: {self.gender}")
        print(f"Height: {self.height}")
        print(f"Genotype: {self.genotype}")
        
    def greet_user(self):
        print(f"Hello, {self.first_name} {self.last_name}! {self.age} years old. {self.gender} with {self.height} cm and {self.genotype} genotype.")

    def increment_login_attempts(self):
        self.login_attempts += 1

    def reset_login_attempts(self):
        self.login_attempts = 0


user = User("Rita", "Peace", "25.", "Female", 170, "B+")

user.describe_user()
user.greet_user()
print(f"Login attempts: {user.login_attempts}")
user.increment_login_attempts()
print(f"Login attempts after increment: {user.login_attempts}")
user.reset_login_attempts()
print(f"Login attempts after reset: {user.login_attempts}")
         

# ====================
# 301
# ====================

class Restaurant:

    def __init__(self, restaurant_name, cuisine_type, ):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"Restaurant name: {self.restaurant_name}")
        print(f"Cuisine type: {self.cuisine_type}")

    def open_restaurant(self):
        print(f"{self.restaurant_name} is open.")


restaurant = Restaurant("The Golden Spoon", "Italian")
print(restaurant.restaurant_name)
print(restaurant.cuisine_type)
restaurant.describe_restaurant()
restaurant.open_restaurant()


restaurant1 = Restaurant("The Golden Spoon", "Italian")
restaurant2 = Restaurant("Dragon Palace", "Chinese")
restaurant3 = Restaurant("Mimi's Place", "Nigerian")

restaurant1.describe_restaurant()
restaurant2.describe_restaurant()
restaurant3.describe_restaurant()


class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type, flavors):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = flavors
    
    def display_flavors(self):
        print(f"Available flavors at {self.restaurant_name}:")
        for flavor in self.flavors:
            print(f"  - {flavor}")


ice_cream = IceCreamStand("Sweet Scoops", "Ice Cream", ["Vanilla", "Chocolate", "Strawberry", "Mint Chip"])
ice_cream.describe_restaurant()
ice_cream.display_flavors()


class User:
    def __init__(self, first_name, last_name, age, gender, height, genotype):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.gender = gender
        self.height = height
        self.genotype = genotype
        self.login_attempts = 0

    def describe_user(self):
        print(f"First name: {self.first_name}")
        print(f"Last name: {self.last_name}")
        print(f"Age: {self.age}")
        print(f"Gender: {self.gender}")
        print(f"Height: {self.height}")
        print(f"Genotype: {self.genotype}")

    def greet_user(self):
        print(f"Hello, {self.first_name} {self.last_name}! {self.age} years old. {self.gender} with {self.height} cm and {self.genotype} genotype.")

    def increment_login_attempts(self):
        self.login_attempts += 1

    def reset_login_attempts(self):
        self.login_attempts = 0

class Privileges:
    def __init__(self, privileges):
        self.privileges = privileges

    def show_privileges(self):
        print("Privileges:")
        for privilege in self.privileges:
            print(f"  - {privilege}")

class Admin(User):

    def __init__(self, first_name, last_name, age, gender, height, genotype, privileges ):
        super().__init__(first_name, last_name, age, gender, height, genotype)
        self.privileges = Privileges(privileges)



admin = Admin("Antho", "Eric", 30, "Male", 180, "O+",
              ["can add post", "can delete post", "can ban user"])
admin.privileges.show_privileges()
admin.greet_user()


admin = Admin("Antho", "Eric", 30, "Male", 180, "O+", [])
admin.privileges_obj = Privileges(["can add post", "can delete post", "can ban user"])
admin.privileges_obj.show_privileges()
admin.greet_user()



class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year


class Battery:
    def __init__(self, battery_size=40):
        self.battery_size = battery_size

    def get_range(self):
        car_range = 150 if self.battery_size == 40 else 225
        print(f"Range: {car_range} miles.")

    def upgrade_battery(self):
        if self.battery_size != 65:
            self.battery_size = 65


class ElectricCar(Car):
    def __init__(self, make, model, year):
        super().__init__(make, model, year)
        self.battery = Battery()



my_car = ElectricCar('nissan', 'leaf', 2026)
my_car.battery.get_range()     
my_car.battery.upgrade_battery()  
my_car.battery.get_range()        


# ====================================
# 310
# ====================================

import random


class Die:
    def __init__(self, sides=6):
        self.sides = sides

    def roll_die(self):
        print(random.randint(1, self.sides))


die6 = Die()

print("6-sided die:")
for _ in range(10):
    die6.roll_die()


die10 = Die(10)

print("10-sided die:")
for _ in range(10):
    die10.roll_die()


die20 = Die(20)

print("20-sided die:")
for _ in range(10):
    die20.roll_die()




lottery_items = [
    1, 2, 3, 4, 5,
    6, 7, 8, 9, 10,
    "A", "B", "C", "D", "E"
]

winning_ticket = random.sample(lottery_items, 4)

print(f"Any ticket matching {winning_ticket} wins a prize!") 

import random


lottery_items = [
    "1", "2", "3", "4", "5",
    "6", "7", "8", "9", "10",
    "A", "B", "C", "D", "E"
]

my_ticket = ["3", "B", "8", "E"]

attempts = 0

while True:
    winning_ticket = random.sample(lottery_items, 4)
    attempts += 1

    if set(winning_ticket) == set(my_ticket):
        break

print(f"It took {attempts} attempts to win!")