#!/usr/bin/python3

# Write a Python program to remove repeated consecutive characters and replace them with single letters and print an updated string.
# Sample Data: ("Red Green White") -> "Red Gren White" ("aabbbcdeffff") -> "abcdef" ("Yellowwooddoor") -> "Yelowodor"

str1 = input("Enter a string : ")

str2 = str1[0]

for i in range(1,len(str1)):
    if str1[i-1] == str1[i]:
        continue
    str2 = str2 + str1[i]

print(str1)
print(str2)
