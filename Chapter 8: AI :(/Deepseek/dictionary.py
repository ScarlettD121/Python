# Creating a dictionary
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}
print(person)  # Output: {'name': 'Alice', 'age': 30, 'city': 'New York'}

# Accessing values using keys
name = person["name"]
age = person["age"]
print("Name:", name)       # Output: Name: Alice
print("Age:", age)         # Output: Age: 30

# Adding a new key-value pair
person["occupation"] = "Engineer"
print(person)              # Output: {'name': 'Alice', 'age': 30, 'city': 'New York', 'occupation': 'Engineer'}

# Modifying an existing value
person["age"] = 31
print(person)              # Output: {'name': 'Alice', 'age': 31, 'city': 'New York', 'occupation': 'Engineer'}

# Removing a key-value pair
del person["city"]
print(person)              # Output: {'name': 'Alice', 'age': 31, 'occupation': 'Engineer'}



# AI GENERATED EXAMPLE CODE FORM LOCAL DEEPSEEK MODEL