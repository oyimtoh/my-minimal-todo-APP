# functions.py

FILEPATH = "todos.txt"

def get_todos(filepath=FILEPATH):
    """Read a text file and return the list of to-dos."""
    try:
        with open(filepath, "r") as file:
            todos = file.readlines()
    except FileNotFoundError:
        # If file doesn’t exist yet, create it and return empty list
        with open(filepath, "w") as file:
            pass
        todos = []
    return todos


def save_todos(todos, filepath=FILEPATH):
    """Write the to-dos list back into the text file."""
    with open(filepath, "w") as file:
        file.writelines(todos)


if __name__ == "__main__":
    print(get_todos())
