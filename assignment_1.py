# TASK 1
# a. Creating variables
integer = 10
float = 3.14
string = "Hello"
boolean = True

# b. Printing each variable with its type
print(integer, type(integer))
print(float, type(float))
print(string, type(string))
print(boolean, type(boolean))




# TASK 2
int_value = int(19.99)         # a. Convert float to integer
print(int_value, type(int_value))

str_value = str(50)             # b. Convert integer to string
print(str_value, type(str_value))

float_value = float("50")               # c. Convert string to float
print(float_value, type(float_value))



# TASK 3
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")        # a & b user input and greeting
print(f"Hello, {first_name} {last_name}!")



# TASK 4
age = 20
print("You are " + str(age) + " years old.")

# b. Explanation
# The error was due to trying to concatenate an integer with a string.
# Converting the integer to a string using str() resolves this issue.




# TASK 5
word = input("What is your favourite word? ")       # a. Ask for favourite word

repeat_count = int(input("How many times would you like to repeat it? "))# b. Ask how many times to repeat it

print((word + " ") * repeat_count)      # c. Print the word repeated the specified number of times







#TASK 6
# Code Snippet:         Error Type
# a. print("Hello     C. SyntaxError
# b. int("abc)        A. ValueError
# c. "age" + 10       B. TypeError