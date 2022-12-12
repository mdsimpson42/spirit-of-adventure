""" Useful methods for working with data files """

def print_file(filename):
    """ load a file and print it to the screen"""
    print("")
    with open("./data/" + filename, encoding="utf-8") as f:
        lines = f.readlines()
        for line in lines:
            print(line, end="")
    print("")
