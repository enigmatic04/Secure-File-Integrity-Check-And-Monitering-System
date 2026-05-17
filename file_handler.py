# file_handler.py

def read_file(filename):

    try:

        with open(filename, 'r') as file:
            data = file.read()

        return data

    except FileNotFoundError:

        print(" File not found")
        return None