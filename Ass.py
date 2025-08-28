# ================================
# Assignment (2) : Python Coding Exercises
# ================================

# -------------------------------
# 1. Strings
# -------------------------------

# 1.1 Define the string "Problem"
s1 = "Problem"
print("1.1:", s1)

# 1.2 Combine two strings
s1 = "Problem"
s2 = "Solving with Python"
combined = s1 + " " + s2
print("1.2:", combined)

# 1.3 Compare "Problem" and "problem"
print("1.3:", "Problem" == "problem")  # False

# 1.4 Compare 1 + 2 == 3 and '1 + 2' == '3'
print("1.4 numeric:", 1 + 2 == 3)        # True
print("1.4 string:", '1 + 2' == '3')     # False


# -------------------------------
# 2. Variables in Calculations
# -------------------------------

import math

# 2.1 Area of a circle with r=4
r = 4
a = math.pi * (r**2)
print("2.1 Area of circle:", a)

# 2.2 Volume of a sphere with r=1.5
r = 1.5
v = (4/3) * math.pi * (r**3)
print("2.2 Volume of sphere:", v)


# -------------------------------
# 3. Determine the Data Type
# -------------------------------

a = 9
print("3.1:", type(a))

a = 9.
print("3.2:", type(a))

a = '9.'
print("3.3:", type(a))

a = (9)
print("3.4:", type(a))   # int

a = False
print("3.5:", type(a))

a = [1,2,3]
print("3.6:", type(a))

a = (1,2,3)
print("3.7:", type(a))

a = {'key': 9}
print("3.8:", type(a))

a = 1 + 9j
print("3.9:", type(a))


# -------------------------------
# 4. Lists
# -------------------------------

# 4.1 Create list
words = ["Problem", "Solving", "With", "Python"]
print("4.1:", words)

# 4.2 Print list as one statement
print("4.2:", " ".join(words))

# 4.3 Empty list to bool
empty_list = []
print("4.3:", bool(empty_list))

# 4.4 Even numbers from 1–10
nums = list(range(1,11))
even_nums = [n for n in nums if n % 2 == 0]
print("4.4:", even_nums)

# 4.5 Odd numbers below 50 descending
nums = list(range(1,50))
odd_desc = [n for n in nums if n % 2 != 0][::-1]
print("4.5:", odd_desc)

# 4.6 Separate strings and numbers
gadgets = ["Mobile", "Laptop", 100, "Camera", 310.28, "Speakers", 27.00,
           "Television", 1000, "Laptop Case", "Camera Lens"]
strings = [x for x in gadgets if isinstance(x, str)]
numbers = [x for x in gadgets if isinstance(x, (int,float))]
print("4.6 Strings:", strings)
print("4.6 Numbers:", numbers)
print("4.6 Strings sorted asc:", sorted(strings))
print("4.6 Strings sorted desc:", sorted(strings, reverse=True))

# 4.7 Fruits uppercase
fruits = ["apple","banana","orange","peach"]
fruits_upper = [f.upper() for f in fruits]
print("4.7:", fruits_upper)


# -------------------------------
# 5. Tuples
# -------------------------------

# 5.1 Access "two"
my_list = ["one", "two", "three"]
my_tuple = ("one", "two", "three")
print("5.1 From list:", my_list[1])
print("5.1 From tuple:", my_tuple[1])

# 5.2 Substitute "two" with 2
my_list[1] = 2
print("5.2 Modified list:", my_list)
print("5.2 Tuples immutable -> cannot modify")


# -------------------------------
# 6. Dictionaries
# -------------------------------

# 6.1 Arabic countries
arabic_countries = [
    {"country": "Egypt", "capital": "Cairo", "cities": ["Alexandria", "Giza", "Luxor"]},
    {"country": "Saudi Arabia", "capital": "Riyadh", "cities": ["Jeddah", "Dammam", "Mecca"]},
    {"country": "Jordan", "capital": "Amman", "cities": ["Zarqa", "Irbid", "Aqaba"]}
]

# 6.2 Print each
print("6.2:")
for country in arabic_countries:
    print(country)

# 6.3 Keys
colors = {'red': '#FF0000', 'green': '#008000', 'blue': '#0000FF'}
colors_list = list(colors.keys())
print("6.3:", colors_list)

# 6.4 Values
colors_hex = list(colors.values())
print("6.4:", colors_hex)

# 6.5 Items
color_items = list(colors.items())
print("6.5:", color_items)

