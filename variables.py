# This is the Python program demonstrating the Variables in Python
# Variable is a container that holds the value. It is used to store data in a program.
# In Python, there are four main types of variables: Integer, Float, String and Boolean.

my_name = "Jeshan Patel" # String Variable
my_residence = "Surat, India" # String Variable
my_age = 23 # Integer Variable
my_experience = 2.5 # Float Variable
is_student = False # Boolean Variable
is_programmer = True # Boolean Variable

print("\n---------- My Introduction ----------\n")
print(f"Hi Everyone! My name is {my_name} and I'm from {my_residence}. I'm {my_age} years old.")

if is_student:
    print("\nI am a student.")
else:
    print(f"\nI'm a programmer with {my_experience} years of experience!")

# Check the type of variables
print("\n---------- Variable Types ----------\n")
print("The type of variables are as follows :\n")
print(f"The type of Variable 'my_name' is : {type(my_name).__name__}")
print(f"The type of Variable 'my_residence' is : {type(my_residence).__name__}")
print(f"The type of Variable 'my_age' is : {type(my_age).__name__}")
print(f"The type of Variable 'my_experience' is : {type(my_experience).__name__}")
print(f"The type of Variable 'is_student' is : {type(is_student).__name__}")
print(f"The type of Variable 'is_programmer' is : {type(is_programmer).__name__}")

# Type Casting of variables
print("\n---------- Type Casting of Variables ----------\n")
print("\nType Casting Operation #1 : Integer to String\n")
print(f"Variable Type 'my_age' Before Type Casting : {type(my_age).__name__}")
my_age = str(my_age) # Type Casting from Integer to String
print(f"Variable Type 'my_age' After Type Casting (int -> str) : {type(my_age).__name__} and Value : {my_age}")
#my_age += 1 : This operation will give an error because we cannot perform arithmetic operations on string type variable.
my_age += "1" # This will concatenate the string "1" to the variable my_age
print(f"Variable 'my_age' after concatenation : {my_age}")

print("\nType Casting Operation #2 : String to Float\n")
print(f"Variable Type 'my_age' Before Type Casting : {type(my_age).__name__}")
my_age = float(my_age) # Type Casting from String to Float
print(f"Variable Type 'my_age' After Type Casting (str -> float) : {type(my_age).__name__} and Value : {my_age}")
#my_age += "1" : This operation will give an error because we cannot perform concatenation operations on float type variable.
my_age += 1.0 # This will add the 1.0 to the variable my_age
print(f"Variable 'my_age' after addition : {my_age}")

print("\nType Casting Operation #3 : Float to Integer\n")
print(f"Variable Type 'my_experience' Before Type Casting : {type(my_experience).__name__}")
my_experience = int(my_experience) # Type Casting from Float to Integer
print(f"Variable Type 'my_experience' After Type Casting (float -> int) : {type(my_experience).__name__} and Value : {my_experience}")
#my_experience += 0.5 : This operation will give an error because we cannot perform floating point arithmetic operations on integer type variable.
my_experience += 1 # This will add the 1 to the variable my_experience
print(f"Variable 'my_experience' after addition : {my_experience}")

print("\nType Casting Operation #4 : String to Boolean\n")
print(f"Variable Type 'my_name' Before Type Casting : {type(my_name).__name__}")
my_name = bool(my_name) # Type Casting from String to Boolean
print(f"Variable Type 'my_name' After Type Casting (str -> bool) : {type(my_name).__name__} and Value : {my_name}")
# In Python, any non-empty string is considered as True when type casted to boolean, and an empty string is considered as False. Since my_name is a non-empty string, it will be type casted to True.
my_name = "" # Assigning an empty string to the variable my_name
print(f"Variable 'my_name' after assigning empty string : {my_name} and Type : {type(my_name).__name__}")
my_name = bool(my_name) # Type Casting from String to Boolean
print(f"Variable Type 'my_name' After Type Casting (str -> bool) : {type(my_name).__name__} and Value : {my_name}")




