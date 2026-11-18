# Creating a dictionary (a profile for a car)
car = {
    "brand": "Tesla",
    "model": "Model 3",
    "year": 2023,
    "is_electric": True
}

# Accessing a value using its key
print(f"The car brand is: {car['brand']}")  # Output: Tesla

# Adding a new key-value pair
car["color"] = "Red"

# Changing an existing value
car["year"] = 2024

# Removing a key-value pair
del car["is_electric"]

print(car)
# Output: {'brand': 'Tesla', 'model': 'Model 3', 'year': 2024, 'color': 'Red'}



# AI GENERATED EXAMPLE CODE FORM LOCAL GEMMA MODEL