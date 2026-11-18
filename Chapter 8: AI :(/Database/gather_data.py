import read_write




def get_data():
    person_data = {
        "name": "",
        "age": 0,
        "city": "",
        "current_year": 0
    }
    person_data["name"] = input("What is your name? ")
    person_data["age"] = int(input("How old are you? "))
    person_data["city"] = input("What city do you live in? ")
    person_data["current_year"] = int(input("What is the current year? "))
    read_write.write_to_file(person_data, person_data["name"])