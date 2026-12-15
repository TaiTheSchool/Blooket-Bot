import random

letters = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]

def RandLetter(length):
    index = 0
    final = ""
    while index < length:
        final += letters[random.randint(0, 25)]
        index += 1
    return final