#!/usr/bin/python3

# Write a Python program to swap commas and dots in a string.
# Sample string: "32.054,23" Expected Output: "32,054.23"

str1 = input()

def translator(a):
    transform = str.maketrans({".":",",",":"."})
    result = a.translate(transform)
    return result

print(translator(str1))
