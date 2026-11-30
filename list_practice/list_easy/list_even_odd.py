#!/usr/bin/python3

# Write a Python program to find the first even and odd number in a given list of numbers

l1_in = input("Enter comma (,) seperated Values : ")

l1 = l1_in.split(",")

print(l1)

for i in l1:
    if int(i)%2 == 0:
        print(i)
        break

for i in l1:
    if int(i)%2 != 0:
        print(i)
        break
