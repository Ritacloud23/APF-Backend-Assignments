
# ANSWER NO: 1
guests = ["Rita", "Nech", "merit"]

for guest in guests:
    print(f"Dear {guest}, I would like to invite you to dinner.")

# ================================================================================
# ================================================================================




# ANSWER NO: 2
guests = ["Rita", "Nech", "merit"]
print(f"{guests[2]} can't make it to dinner.")
guests[2] = "peace"
for guest in guests:
    print(f"Dear {guest}, I would like to invite you to dinner.")


# =================================================================================
# =================================================================================



# ANSWER NO: 3
guests = ["Rita", "Nech", "merit"]
print("I found a bigger dinner table, so I am inviting more people.")
guests.insert(0, "Marta")
guests.insert(2, "loveth")
guests.append("peace")

for guest in guests:
    print(f"Dear {guest}, I would like to invite you to dinner.")


guests = ["Rita", "Nech", "merit"]
print("I found a bigger dinner table, so I am inviting more people.")
guests.insert(0, "Marta")
guests.insert(2, "loveth")
guests.append("peace")

for guest in guests:
    print(f"Dear {guest}, I would like to invite you to dinner.")


guests = ["Rita", "Nech", "merit"]
print("I found a bigger dinner table, so I am inviting more people.")
guests.insert(0, "Marta")
guests.insert(2, "loveth")
guests.append("peace")

for guest in guests:
    print(f"Dear {guest}, I would like to invite you to dinner.")


guests = ["Rita", "Nech", "merit"]
print("I found a bigger dinner table, so I am inviting more people.")
guests.insert(0, "Marta")
guests.insert(2, "loveth")
guests.append("peace")

for guest in guests:
    print(f"Dear {guest}, I would like to invite you to dinner.")


guests = ["Rita", "Nech", "merit"]
print("I found a bigger dinner table, so I am inviting more people.")
guests.insert(0, "Marta")
guests.insert(2, "loveth")
guests.append("peace")

for guest in guests:
    print(f"Dear {guest}, I would like to invite you to dinner.")


guests = ["Rita", "Nech", "merit"]
print("I found a bigger dinner table, so I am inviting more people.")
guests.insert(0, "Marta")
guests.insert(2, "loveth")
guests.append("peace")

for guest in guests:
    print(f"Dear {guest}, I would like to invite you to dinner.")


guests = ["Rita", "Nech", "merit"]
print("I found a bigger dinner table, so I am inviting more people.")
guests.insert(0, "Marta")
guests.insert(2, "loveth")
guests.append("peace")

for guest in guests:
    print(f"Dear {guest}, I would like to invite you to dinner.")

guests = ["Rita", "Nech", "merit"]
print("I found a bigger dinner table, so I am inviting more people.")
guests.insert(0, "Marta")
guests.insert(2, "loveth")
guests.append("peace")

for guest in guests:
    print(f"Dear {guest}, I would like to invite you to dinner.")

# ================================================================================
# ================================================================================



# ANSWER NO: 4
guests = ["Rita", "Nech", "merit", "Marta", "loveth", "peace"]
print("I can invite only two people for dinner.")

while len(guests) > 2:
    removed_guest = guests.pop()
    print(f"Sorry {removed_guest}, I can't invite you to dinner.")

for guest in guests:
    print(f"Dear {guest}, you're still invited to dinner.")

del guests[0]
del guests[0]
print(guests)


# ================================================================================
# ================================================================================


# ANSWER NO: 5
places = ["london", "Paris", "paris", "poland", "New York"]


print(places)

print(sorted(places))

print(places)

print(sorted(places, reverse=True))

print(places)

places.reverse()
print(places)

places.reverse()
print(places)

places.sort()
print(places)

places.sort(reverse=True)
print(places)

# ================================================================================
# ================================================================================


# ANSWER NO: 6
guests = ["Rita", "Nech", "merit", "Marta", "loveth", "peace"]
print(f"I am inviting {len(guests)} people to dinner.")

# ================================================================================
# ================================================================================


# ANSWER NO: 7
mountains = ["Enugu", "Kilimanjaro", "lagos", "jos", "McKinley"]
print(mountains)
print(sorted(mountains))
mountains.insert(0, "churchill")
print(mountains)
mountains.append("McKinley")
print(len(mountains))
mountains.reverse()
print(mountains)
mountains.sort()
print(mountains)

# ================================================================================
# ================================================================================


# ANSWER NO: 8
for number in range(1, 21):
    print(number)

# ================================================================================
# ================================================================================


# ANSWER NO: 9
numbers = list(range(1, 1000001))
number_list = []
for number in numbers:
    number_list.append(number)
    print(number_list)
# ================================================================================
# ================================================================================


# ANSWER NO: 10
numbers = list(range(1, 1000001))
print(min(numbers))
print(max(numbers))
print(sum(numbers))

# ================================================================================
# ================================================================================


# ANSWER NO: 11
for number in range(1, 21, 2):
    print(number)

# ================================================================================
# ================================================================================


# ANSWER NO: 12
number_list = []
for number in range(3, 31, 3):
    if number % 3 == 0:
        number_list.append(number)
print(number_list)

# ================================================================================
# ================================================================================



# ANSWER NO: 13
cubes = []
for number in range(1, 11):
    cubes.append(number**3)
print(cubes)

# ================================================================================
# ================================================================================

# ANSWER NO: 14
cubes = [number**3 for number in range(1, 11)]
print(cubes)

# ================================================================================
# ================================================================================


# ANSWER NO: 15
cubes = [number**3 for number in range(1, 11)]
print("The first three items in the list are:", cubes[:3])
print("Three items from the middle of the list are:", cubes[4:7])
print("The last three items in the list are:", cubes[-3:]) 

# =============================================================================
# =============================================================================


# ANSWER NO: 16
pizzas = ["pepperoni", "cheese", "sausage"]
friend_pizzas = pizzas.copy()
pizzas.append("hawaiian")
friend_pizzas.append("margherita")
print("My favorite pizzas are:")
for pizza in pizzas:
    print(f"  {pizza}")
print("My friend's favorite pizzas are:")
for pizza in friend_pizzas:
    print(f"  {pizza}")

# =============================================================================
# =============================================================================



# ANSWER NO: 17
foods = ["pizza", "pasta", "sushi", "ice cream", "burger", "tacos"]
friend_foods = ["pizza", "pasta", "sushi", "ice cream", "burger", "tacos"]
print("My favorite foods are:")
for food in foods:
    print(f"  {food}")
print("My friend's favorite foods are:")
for food in friend_foods:
    print(f"  {food}")

# ==================================================================
# ==================================================================

# ANSWER NO: 18

foods = ("pizza", "pasta", "salad", "soup", "ice cream")

for food in foods:
	print(food)


try:
	foods[0] = "burger"
except TypeError:
	print("The menu cannot be modified.")


foods = ("pizza", "pasta", "steak", "sushi", "cake")

for food in foods:
	print(food)
# =====================================================================
# =====================================================================

car = "subaru"
age = 25
favorite_color = "blue"

print("Is car == 'subaru'? I predict True.")
print(car == "subaru")
print("Is age > 18? I predict True.")
print(age > 18)
print("Is favorite_color == 'blue'? I predict True.")
print(favorite_color == "blue")
print("Is age == 25? I predict True.")
print(age == 25)
print("Is car != 'audi'? I predict True.")
print(car != "audi")

print("Is car == 'audi'? I predict False.")
print(car == "audi")
print("Is age < 18? I predict False.")
print(age < 18)
print("Is favorite_color == 'red'? I predict False.")
print(favorite_color == "red")
print("Is age == 30? I predict False.")
print(age == 30)
print("Is car != 'subaru'? I predict False.")
print(car != "subaru")

# =====================================================================
# =====================================================================



favorite_colors = ["blue", "green", "white"]

print(f"Is 'blue' in favorite_colors? I predict {'blue'not in favorite_colors}")

print(f"Is 'orange' in favorite_colors? I predict {'orange' in favorite_colors}")

print(f"Is 'red' in favorite_colors? I predict {'red' not in favorite_colors}")

print(f"Is 'yellow' in favorite_colors? I predict {'yellow' not in favorite_colors}")

# =====================================================================
# =====================================================================

name = "Rita"
print(name == "Rita")
print(name != "Amara")

print(name.lower() == "rita")


age = 25
print(age == 25)
print(age != 30)
print(age > 20)
print(age < 30)
print(age >= 25)
print(age <= 25)


print(age > 18 and age < 30)


print(age < 18 or age > 20)


foods = ["rice", "beans", "yam"]
print("rice" in foods)


print("pizza" not in foods)

# =====================================================================
# =====================================================================




alien_color = "green"
if alien_color == "green":
	print("The player just earned 5 points.")


alien_color = "red"
if alien_color == "green":
	print("The player just earned 5 points.")

# ======================================================================
# ======================================================================


alien_color = "green"

if alien_color == "green":
	
	print("The player just earned 5 points for shooting the alien.")
else:
	print("The player just earned 10 points.")

alien_color = "red"

if alien_color == "green":
	
	print("The player just earned 5 points for shooting the alien.")
else:
	print("The player just earned 10 points.")


# ======================================================================
# ======================================================================

age = 30

if age < 2:
	print("The person is a baby.")
elif age < 4:
	print("The person is a toddler.")
elif age < 13:
	print("The person is a kid.")
elif age < 20:
	print("The person is a teenager.")
elif age < 65:
	print("The person is an adult.")
else:
	print("The person is an elder.")

# ========================================================================
# ========================================================================


favorite_fruits = ["bananas", "apples", "mangos"]

if "bananas" in favorite_fruits:
	print("You really like bananas!")
	
if "apples" in favorite_fruits:
	print("You really like apples!")
	
if "mangos" in favorite_fruits:
	print("You really like mangos!")
	
if "oranges" in favorite_fruits:
	print("You really like oranges!")
	
if "strawberries" in favorite_fruits:
	print("You really like strawberries!")

# ========================================================================
# ========================================================================

usernames = ["admin", "Jane", "Ava", "king", "Mary"]

for username in usernames:
	
	if username == "admin":
		print("Hello admin, would you like to see a status report?")
	else:
		print(f"Hello {username}, thank you for logging in again.")

# ========================================================================
# ========================================================================

usernames = []

if usernames:
	for username in usernames:
		if username == "admin":
			print("Hello admin, would you like to see a status report?")
		else:
			print(f"Hello {username}, thank you for logging in again.")
else:
	print("We need to find some users!")

# ========================================================================
# ========================================================================

current_users = ["Alice", "Brian", "John", "Maria", "David"]
new_users = ["john", "Sarah", "mike", "ALICE", "Nina"]

current_users_lower = [username.lower() for username in current_users]

for username in new_users:
	if username.lower() in current_users_lower:
		print(f"The username '{username}' is already used. Please enter a new username.")
	else:
		print(f"The username '{username}' is available.")

# ========================================================================
# ========================================================================

i =list(range(1, 10))

for i in i:
	if i == 1:
		ending = "st"
	elif i == 2:
		ending = "nd"
	elif i == 3:
		ending = "rd"
	else:
		ending = "th"
	print(f"{i}{ending}")

# ========================================================================
# ========================================================================

topping = input("Enter a pizza topping (or 'quit' to finish): ")

while topping.lower() != "quit":
	
	print(f"I'll add {topping} to your pizza.")
	
	topping = input("Enter another pizza topping (or 'quit' to finish): ")

# ========================================================================
# ========================================================================

while True:
	age_input = input("Enter your age (or 'quit' to finish): ")
	if age_input.lower() == "quit":
		break

	age = int("12")
	if age < 3:
		ticket = "free"
	elif age <= 12:
		ticket = "$10"
	else:
		ticket = "$15"

	print(f"Your movie ticket costs {ticket}.")

# ========================================================================
# ========================================================================


prompt = "Enter a pizza topping (or 'quit' to finish): "
topping = input(prompt)
while topping.lower() != "quit":
	print(f"I'll add {topping} to your pizza.")
	topping = input(prompt)


active = True
while active:
	topping = input("Enter a pizza topping (or 'quit' to finish): ")
	if topping.lower() == "quit":
		active = False
	else:
		print(f"I'll add {topping} to your pizza.")


while True:
	topping = input("Enter a pizza topping (or 'quit' to finish): ")
	if topping.lower() == "quit":
		break
	print(f"I'll add {topping} to your pizza.")




sandwich_orders = ["tuna", "turkey", "grilled cheese", "club"]
finished_sandwiches = []

for sandwich in sandwich_orders:
    for each_sandwich in sandwich_orders:
        print(f"I made your {each_sandwich} sandwich.")
    print(f"I made your {sandwich} sandwich.")
    finished_sandwiches.append(sandwich)

print("\nThe following sandwiches were made:")
for sandwich in finished_sandwiches:
    print(f"- {sandwich} sandwich")



sandwich_orders = ["tuna", "pastrami", "turkey", "pastrami", "grilled cheese", "pastrami", "club"]
finished_sandwiches = []

print("The deli has run out of pastrami.")
while "pastrami" in sandwich_orders and len(sandwich_orders) > 0:
	sandwich_orders.remove("pastrami")

for sandwich in sandwich_orders:
	print(f"I made your {sandwich} sandwich.")
	finished_sandwiches.append(sandwich)


poll_results = {}

while True:
	name = input("What is your name? (Enter 'q' to quit): ")
	if name.lower() == "q":
		break

	destination = input(
		"If you could visit one place in the world, where would you go? "
	)
	poll_results[name] = destination

print("\n--- Dream Vacation Poll Results ---")
for name, destination in poll_results.items():
	print(f"{name} would like to visit {destination}.")




def two_sum(nums, target):
	seen = {}
	for index, number in enumerate(nums):
		complement = target - number
		if complement in seen:
			return [seen[complement], index]
		seen[number] = index
	return []


nums = [3, 2, 4]
target = 6
print(two_sum(nums, target))