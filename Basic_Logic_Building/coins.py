#!/usr/bin/python3

amount = int(input("Enter the total Amount : "))

count = 0

list1 = [2000,500,100,10,5,2,1]

for i in list1:
    count = 0
    if amount >= i:
        count = amount // i
        amount = amount%i
        print(f"No of {i} notes : {count}")

