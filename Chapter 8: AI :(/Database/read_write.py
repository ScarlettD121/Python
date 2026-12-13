# AI model used: deepseek-coder-v2-lite-instruct
# the model was used to generate python code for writing a dictionary to a file 
# the model was also used to generate python code for read form a file code was modified my me
import json


def write_to_file(data, filename):
    """
    Writes a dictionary to a file using JSON format.

    :param data: Dictionary to be written to the file.
    :param filename: Name of the file where the dictionary will be saved.
    """
    try:
        with open(filename, 'w') as file: # The use of "with" will close the file as soon as the code inside is finished running
            json.dump(data, file)
        print("Dictionary has been successfully written to the file.")
    except Exception as e:
        print(f"An error occurred while writing to the file: {e}")

def read_dict_from_file(filename):
    """
    Reads a dictionary from a file in JSON format.

    :param filename: Name of the file where the dictionary was saved.
    :return: Dictionary loaded from the file.
    """
    try:
        with open(filename, 'r') as file: # The use of "with" will close the file as soon as the code inside is finished running
            data_dict = json.load(file)
        print("Dictionary has been successfully read from the file.")
        return data_dict
    except FileNotFoundError:
        print(f"The file {filename} does not exist.")
        return 404
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")
        return None