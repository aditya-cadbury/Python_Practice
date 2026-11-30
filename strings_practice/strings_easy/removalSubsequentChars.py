#!/usr/bin/python3

# Write a Python program that takes a string and removes all subsequent occurrences of its first character
# (replacing them with an empty string ''), while keeping the very first character intact.

def removeSubsChars(a):
    target = a[0]
    result = target
    for i in a[1:]:
        if i != target:
            result = result + i
    return result

# MAIN
str1 = input("Enter the input string : ")
result = removeSubsChars(str1)
print(result)


