# Exercises - Day 2

# Exercises: Level 1
first_name = "Yasmin"
last_name = "Kay"
full_name = first_name + " " + last_name
country = "England"
city = "London"
age = 25
year = 2001
is_married = False
is_true = True
is_light_on = True
# Declaring multiple variables in one line
first_name, last_name, age, is_married = "Yasmin", "kay", "25", False

# Exercises: Level 2
print(type(first_name))
print(len(first_name))
# Comparing length of first and last name
print(len(first_name) > len(last_name))
"""
Declare 5 as num_one and 4 as num_two
Add num_one and num_two and assign the value to a variable total
"""
num_one = 5
num_two = 4
total = num_one + num_two
print(total)
# Subtract num_two from num_one and assign the value to a variable diff
diff = num_one - num_two
print(diff)
# Multiply num_two and num_one and assign the value to a variable product
product = num_one * num_two
print(product)
# Divide num_one by num_two and assign the value to a variable division
division = num_one / num_two
print(division)
"""
Use modulus division to find num_two divided by num_one and assign the value
to a variable remainder
"""
remainder = num_two % num_one
print(remainder)
"""
Calculate num_one to the power of num_two and assign the value
to a variable exp
"""
exp = num_one ** num_two
print(exp)
"""
Find floor division of num_one by num_two and assign the value to a variable
 floor_division
"""
floor_division = num_one // num_two
print(floor_division)
"""
The radius of a circle is 30 meters.
1) Calculate the area of a circle and assign the value to a variable name of
area_of_circle
2) Calculate the circumference of a circle and assign the value to a variable
name of circum_of_circle
3) Take radius as user input and calculate the area.

"""
radius = 30
pi = 3.14
area_of_circle = pi * radius**2
print(area_of_circle)

circum_of_circle = 2 * pi * radius
print(circum_of_circle)

radius = float(input("what is the radius"))
area = pi * radius**2
"""
Use the built-in input function to get first name, last name, country and age
from a user and store the value to their corresponding variable names
"""
first_name = input("What is your first name")
print(first_name)

last_name = input("What is your last name?")
print(last_name)

country = input("what country do you live in?")
print(country)

age = int(input("How old are you?"))
print(age)
