#  ANSWER NO: 247

# def make_shirt(size):
#     print(f"\n summarizing the {size} of the shirt and the message printed on it.")

# make_shirt("size")        
# make_shirt(size= "massage")  
# make_shirt(size= "printed")

# ================================================================================
# ================================================================================

# def make_shirt(large, medium):
#     print(f"\nI love Python. Make a {large} shirt and a {medium} shirt with the default message, and a shirt of any size with a different message")

# make_shirt(large="large", medium="medium")

# ================================================================================
# ================================================================================

# def describe_city(city, country="Iceland"):
#     print(f"{city} is in {country}.")


# describe_city("Reykjavik")
# describe_city("Akureyri")
# describe_city("Paris", "France")

# ================================================================================
# ================================================================================

# ANSWER NO: 255

# def city_country(city, country):
# 	return f"{city}, {country}"


# print(city_country("Santiago", "Chile"))
# print(city_country("Paris", "France"))
# print(city_country("Tokyo", "Japan"))

# ================================================================================
# ================================================================================

# def make_album(artist, title, songs=None):
# 	"""Return a dictionary describing a music album."""
# 	album = {"artist": artist, "title": title}
# 	if songs is not None:
# 		album["songs"] = songs
# 	return album


# print(make_album("Adele", "25"))
# print(make_album("The Beatles", "Abbey Road"))
# print(make_album("Taylor Swift", "1989"))
# print(make_album("Michael Jackson", "Thriller", songs=9))

# ================================================================================
# ================================================================================



# def make_album(artist, title, songs=None):
#     """Return a dictionary describing a music album."""
#     album = {"artist": artist, "title": title}
#     if songs is not None:
#         album["songs"] = songs
#     return album


# while True:
#     artist = input("Enter the album artist (or 'quit' to exit): ")
#     if artist.lower() == 'quit':
#         break

#     title = input("Enter the album title (or 'quit' to exit): ")
#     if title.lower() == 'quit':
#         break

#     print(make_album(artist, title))

# =========================================================================
# =========================================================================

# ANSWER NO:261

# def show_messages(message):
#     print(f"thank you for the {message} you sent to me")
#     print(f"hope you got the {message} i sent to you")


# show_messages("message")


# def send_messages(text, messages):
#     print(f"thank you for the {text} {messages} you sent to me")
#     print(f"hope you got the {text} {messages} i sent to you")

#     send_messages("text", "messages")
#     send_messages(text="text", messages="messages")


# messages = [
# 	"Hello, how are you?",
# 	"Have a great day!",
# 	"Keep learning Python!",
# ]


# def show_messages(messages):
# 	"""Print each message in the list."""
# 	for message in messages:
# 		print(message)


# show_messages(messages)

# =========================================================================
# =========================================================================

# def send_messages(messages, sent_messages):
#     while messages:
#         current_message = messages.pop(0)
#         print(current_message)
#         sent_messages.append(current_message)

# messages = [
# 	"Hello, how are you?",
# 	"Have a great day!",
# 	"Keep learning Python!",
# ]
# sent_messages = []

# send_messages(messages, sent_messages)

# print("\noriginal_list (should be empty):")
# print(messages)
# print("\nsent messages:")
# print(sent_messages)



# def send_messages(messages, sent_messages):
# 	while messages:
# 		current_message = messages.pop(0)
# 		print(current_message)
# 		sent_messages.append(current_message)

# messages = [
# 	"Hello, how are you?",
# 	"Have a great day!",
# 	"Keep learning Python!",
# ]
# sent_messages = []

# send_messages(messages.copy(), sent_messages)

# print("\noriginal list:")
# print(messages)
# print("\nsent messages:")
# print(sent_messages)

# =========================================================================
# =========================================================================

# ANSWER NO: 266
            # (A)
# def make_sandwich(*items):
# 	"""Print a summary of a sandwich order."""
# 	print(f"Sandwich ordered with: {', '.join(items)}")


# make_sandwich("turkey", "cheese")
# make_sandwich("chicken", "lettuce", "tomato")
# make_sandwich("tuna", "onion", "pickles", "mustard")
# =========================================================================
# =========================================================================

# ANSWER (B)

# def build_profile(first, last, **user_info):
#     """Build a profile dictionary from a name and additional information."""
#     user_info["first"] = first
#     user_info["last"] = last
#     return user_info


# my_profile = build_profile(
#     "Rita",
#     "Nnenna",
#     age=25,
#     occupation="software engineer",
#     hobby="Traveling",
# )

# print(my_profile)

# =========================================================================
# =========================================================================

# (C)

# def make_car(manufacturer, model, **car_info):
#     # """Return a dictionary containing required and optional car details."""
#     car = {"manufacturer": manufacturer, "model": model}
#     car.update(car_info)
#     return car


# car = make_car("subaru", "outback", color="blue", tow_package=True)
# print(car)

# =========================================================================


# ANSWER NO:4---------------PAGE 342

# # a...........>
# first_number = input("Please enter a number: ")
# second_number = input("Please enter another number: ")

# try:
#     first_number = int(first_number)
#     second_number = int(second_number)
# except ValueError:
#     print("Sorry, you need to enter numbers only.")
# else:
#     sum_of_numbers = first_number + second_number
#     print(f"The sum of your numbers is {sum_of_numbers}.")

# # b...........>
# while True:
#     first_number = input("Please enter a number: / or 'q' to quit: ")
#     if first_number == 'q':
#         break

#     second_number = input("Please enter another number: / or 'q' to quit: ")
#     if second_number == 'q':
#         break

#     try:
#         first_number = int(first_number)
#         second_number = int(second_number)
#     except ValueError:
#         print("Sorry, you need to enter numbers only.")
#     else:
#         sum_of_numbers = first_number + second_number
#         print(f"The sum of your numbers is {sum_of_numbers}.")
    
# # c........>
# cat_names = ['Whiskers', 'Mittens', 'Shadow']
# dog_names = ['Rex', 'Buddy', 'Max']

# with open('cats.txt', 'w') as file:
#     file.writelines(f"{1+i}: {name}\n" for i, name in enumerate(cat_names))


# with open('dogs.txt', 'w') as file:
#     file.writelines(f"{1+i}: {name}\n" for i, name in enumerate(dog_names))


# filenames = ['cats.txt', 'dogs.txt']

# for filename in filenames:
#     try:
#         with open(filename) as file:
#             contents = file.read()
#     except FileNotFoundError:
#         print(f"Sorry, the file {filename} is missing.")
#     else:
#         print(f"Contents of {filename}:\n")
#         print(contents)

# # d.........>
# filenames = ['cats.txt', 'dogs.txt']

# for filename in filenames:
#     try:
#         with open(filename) as file:
#             contents = file.read()
#     except FileNotFoundError:
#         pass
#     else:
#         print(f"Contents of {filename}:")
#         print(contents)

# # e...........>
# from urllib.request import Request, urlopen

# urls = [
#     'https://www.gutenberg.org/cache/epub/11/pg11.txt',      # Alice's Adventures in Wonderland
#     'https://www.gutenberg.org/cache/epub/42671/pg42671.txt' # Pride and Prejudice
# ]

# for url in urls:
#     try:
#         request = Request(url, headers={'User-Agent': 'Mozilla/5.0'})
#         with urlopen(request) as response:
#             contents = response.read().decode('utf-8')
#     except Exception as e:
#         print(f"Sorry, could not access the file at {url}.")
#         print(f"Error: {e}")
#     else:
#         contents_lower = contents.lower()

#         approx_count = contents_lower.count('the')
#         tighter_count = contents_lower.count('the ')

#         print(f"--- {url} ---")
#         print(f"Approximate count of 'the': {approx_count}")
#         print(f"Tighter count of 'the ' (with space): {tighter_count}")
#         print()

# # ====================================================================================================================

# # ANSWER NO:5..........PAGE 192
# # a.........>
# person = {
#     'first_name': 'Chinecherem',
#     'last_name': 'Chukwu',
#     'age': 27,
#     'city': 'Enugu State',
# }

# print(f"First name: {person['first_name']}")
# print(f"Last name: {person['last_name']}")
# print(f"Age: {person['age']}")
# print(f"City: {person['city']}")

# # b..........>
# favorite_numbers = {
# 	'abigail' : 27,
#     'rita' : 28,
#     'amara' : 28,
#     'chidinma' : 33,
#     'stanley' : 21,
# }

# for i, (name, number) in enumerate (favorite_numbers.items()):
#     print(f"{1+i}: {name.title()}'s favorite number is {number}.\n")

# # c..........>
# glossary = {
#     'variable': 'A name that refers to a value stored in memory.',
#     'function': 'A named block of reusable code that performs a specific task.',
#     'list': 'An ordered, changeable collection of items enclosed in square brackets.',
#     'dictionary': 'A collection of key-value pairs enclosed in curly braces.',
#     'loop': 'A structure that repeats a block of code multiple times.',
# }

# print(f"-- Variable: {glossary['variable']}\n")
# print(f"-- Function: {glossary['function']}\n")
# print(f"-- List: {glossary['list']}\n")
# print(f"-- Dictionary: {glossary['dictionary']}\n")
# print(f"-- Loop: {glossary['loop']}\n")

# # ====================================================================================================================

# # ANSWER N0:6---------PAGE 201

# # a.........>
# glossary = {
#     'variable': 'A name that refers to a value stored in memory.',
#     'function': 'A named block of reusable code that performs a specific task.',
#     'list': 'An ordered, changeable collection of items enclosed in square brackets.',
#     'dictionary': 'A collection of key-value pairs enclosed in curly braces.',
#     'loop': 'A structure that repeats a block of code multiple times.',
#       'string': 'A sequence of characters enclosed in quotes, used to represent text.',
#     'boolean': 'A data type that holds either True or False.',
#     'parameter': 'A variable listed inside the parentheses in a function definition.',
#     'argument': 'A value passed into a function when it is called.',
#     'index': 'The numbered position of an item in a list or string, starting at 0.'
# }

# for i, (word, meaning) in enumerate (glossary.items()):
#     print(f"{1+i}: {word.title()}: {meaning}\n")

# # b.........>
# rivers = {
#     'nile': 'egypt',
#     'amazon': 'brazil',
#     'yangtze': 'china',
# }

# for i, (river, country) in enumerate (rivers.items()):
#     print(f"{1+i}: The {river.title()} runs through {country.title()}.\n")

# print()

# for i, river in enumerate (rivers.keys()):
#     print(f"{1+i}: {river.title()}")

# print()

# for i, country in enumerate (rivers.values()):
#     print(f"{1+i}: {country.title()}")

# # c..........>
# favorite_languages = {
#     'jen': 'python',
#     'sarah': 'c',
#     'rita': 'typescript',
#     'edward': 'ruby',
#     'abigail': 'python',
# }

# people_to_poll = ['jen', 'sarah', 'rita', 'edward', 'amara', 'abigail']

# for i, person in enumerate(people_to_poll):
#     if person in (favorite_languages.keys()):
#         print(f"{1+i}: Thank you, {person.title()}, for taking the poll.")
#     else:
#         print(f"{person.title()}, please take our poll!")

# # ===================================================================================================================

# # ANSWER NO:7-------PAGE 210
# # a.........>
# person_1 = {
#     'first_name': 'Chinecherem',
#     'last_name': 'Chukwu',
#     'age': 27,
#     'city': 'Enugu State',
# }

# person_2 = {
#     'first_name': 'Amara',
#     'last_name': 'Okafor',
#     'age': 34,
#     'city': 'Lagos',
# }

# person_3 = {
#     'first_name': 'Tunde',
#     'last_name': 'Bello',
#     'age': 22,
#     'city': 'Abuja',
# }

# people = [person_1, person_2, person_3]

# for person in people:
#     print(f"--First name: {person['first_name']}")
#     print(f"--Last name: {person['last_name']}")
#     print(f"--Age: {person['age']}")
#     print(f"--City: {person['city']}\n")

# # b........>
# pet_1 = {
#     'animal_type': 'dog',
#     'owner': 'Chidinma',
# }

# pet_2 = {
#     'animal_type': 'cat',
#     'owner': 'Emeka',
# }

# pet_3 = {
#     'animal_type': 'parrot',
#     'owner': 'Bisi',
# }

# pet_4 = {
#     'animal_type': 'rabbit',
#     'owner': 'Ifeanyi',
# }

# pet_5 = {
#     'animal_type': 'goldfish',
#     'owner': 'Ngozi',
# }

# pets = [pet_1, pet_2, pet_3, pet_4, pet_5]

# for pet in pets:
#     print(f"Animal type: {pet['animal_type'].title()}")
#     print(f"Owner: {pet['owner']}\n")

# # c........>
# favorite_places = {
#     'chidinma': ['Paris', 'Tokyo', 'Cape Town'],
#     'amara': ['Lagos', 'Dubai', 'Canada'],
#     'tunde': ['London', 'Accra', 'Nairobi'],
# }

# for name, places in favorite_places.items():
#     print(f"\n{name.title()}'s favorite places are:")
#     for i, place in enumerate (places):
#         print(f"\t{1+i}: {place}")

# # d........>
# favorite_numbers = {
# 	'abigail': [27, 45],
#     'rita': [28, 32],
#     'amara': [28, 34],
#     'chidinma': [33, 54],
#     'stanley': [21, 31],
# }

# for i, (name, number) in enumerate (favorite_numbers.items()):
#     print(f"{1+i}: {name.title()}'s favorite numbers are: {number}.\n")

# # e.........>
# cities = {
#     'lagos': {
#         'country': 'nigeria',
#         'population': 21000000,
#         'fact': 'It is the largest city in Africa by population.',
#     },
#     'tokyo': {
#         'country': 'japan',
#         'population': 14000000,
#         'fact': 'It is the most populous metropolitan area in the world.',
#     },
#     'cairo': {
#         'country': 'egypt',
#         'population': 10000000,
#         'fact': 'It sits near the ancient Giza pyramid complex.',
#     },
# }

# for city, city_info in cities.items():
#     print(f"\n--City: {city.title()}")
#     country = city_info['country']
#     population = city_info['population']
#     fact = city_info['fact']

#     print(f"\tCountry: {country.title()}")
#     print(f"\tPopulation: {population:,}")
#     print(f"\tFact: {fact}")

# # f........>
# users = {
#     'aeinstein': {
#         'first': 'albert',
#         'last': 'einstein',
#         'location': 'princeton',
#     },
#     'mcurie': {
#         'first': 'marie',
#         'last': 'curie',
#         'location': 'paris',
#     },
# }

# def add_user(users, username, **kwargs):
#     """Add a new user to the users dictionary using keyword arguments."""
#     users[username] = kwargs

# add_user(users, 'cneche', first='neche', last='chukwu', location='enugu state')
# add_user(users, 'cbishop', first='bishop', last='chukwu', location='rivers state')


# for username, user_info in users.items():
#     print(f"\nUsername: {username}")
#     full_name = f"{user_info['first']} {user_info['last']}"
#     location = user_info['location']
#     print(f"\tFull name: {full_name.title()}")
#     print(f"\tLocation: {location.title()}")