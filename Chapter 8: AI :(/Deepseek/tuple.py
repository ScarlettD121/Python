# Creating a tuple
point = (3, 4)
print("Coordinates:", point)  # Output: Coordinates: (3, 4)

# Accessing elements in a tuple
x = point[0]
y = point[1]
print("X coordinate:", x)       # Output: X coordinate: 3
print("Y coordinate:", y)       # Output: Y coordinate: 4

# Returning multiple values from a function using a tuple
def get_person_info():
    name = "Alice"
    age = 30
    city = "New York"
    return (name, age, city)

person = get_person_info()
print("Person Info:", person)     # Output: Person Info: ('Alice', 30, 'New York')

# Unpacking a tuple
name, age, city = get_person_info()
print("Name:", name)              # Output: Name: Alice
print("Age:", age)                # Output: Age: 30
print("City:", city)              # Output: City: New York


# AI GENERATED EXAMPLE CODE FORM LOCAL DEEPSEEK MODEL