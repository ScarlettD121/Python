# Creating a tuple (representing a point on a map)
location = ("40.7128", "-74.0060")

# Accessing items by index
latitude = location[0]
print(f"Latitude: {latitude}")

# Unpacking a tuple (assigning values to variables)
x, y = (10, 20)
print(f"X coordinate: {x}, Y coordinate: {y}")

# Trying to change a tuple will result in an error:
# location[0] = "50.0"  # This would raise a TypeError



# AI GENERATED EXAMPLE CODE FORM LOCAL GEMMA MODEL