#!/usr/bin/python3

units = int(input("Enter the Value of Electricity Units : "))

if units <= 100:
    print("Electricity was Free For You!!")
elif units > 100 and units <=200:
    value = units % 100
    charge = value * 5
    print(f"Electrcity Amount : {charge}")
else:
    value = units - 200
    charge = (value * 10) + (100 * 5)
    print(f"Electricity amount : {charge}")

