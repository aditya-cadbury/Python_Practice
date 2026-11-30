#!/usr/bin/python3

num = input("Enter a number : ")

a = len(num)

sum = 0

for i in num:
    print(f"{i}^{a} + ",end = "")
    sum = sum + (int(i)**a)
print()
print(sum)


