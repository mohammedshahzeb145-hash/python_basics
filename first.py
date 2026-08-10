# this is my first code in python
print ("hello world")
print("and i love what i do")

# variable = a container for a value (string, integer, float, boolean)
#            A variable behaves as if it was the value it contains

# string = a series of characters surrounded by quotes
first_name = "mohammad"
food="biryani"
phone_number="+923008888888"

print(first_name)
print(f"my name is {first_name} and i love to eat {food} and my phone number is {phone_number}")

# integer = a whole number, positive or negative, without decimals, of unlimited length
age = 20
quantity = 4
number_of_frogs = 10

print(f"my age is {age}")
print(f"Till now,I have lived {age} years and I have {quantity} items and {number_of_frogs} frogs")

 # float = a number, positive or negative, containing one or more decimals
temperature = 20.5
gpa = 9.9
spend = 59.75
distance = 1.5

print(f"the temperature is {temperature} degree celsius")
print(f"Today, the temperature is {temperature} degree celsius but  i got {gpa} gpa and i spend {spend} dollars and have to walk back to home again {distance} km distance")

# Boolean = True or False value

is_student = True
for_sale = False
is_hungry = False

print(f"i am a student: {is_student}")

if is_student:
    print("i am a student")
else:
    print("i am not a student")


if for_sale:
        print("i am for sale")
else:
    print("i was never for sale")

if is_hungry:
     print("i am very hungry")
else:
     print("i was never even hit by pain of hunger")

# typecasting = converting the data type of a value to another data type
#               str(), int(), float(), bool()

name = ""
age = 25
distance = 100.5765
is_student = False

print(type(name))
print(type(age))
print(type(distance))
print(type(is_student))

age = str(age)
print(type(age))
age += "5"

# With this if skip interring name then will give false and if enter name then will give true
name = bool(name)
print(name)

age = float(age)
print(age)

distance = int(distance)
print(distance)
