#!/usr/bin/python3

yearin = int(input('Enter the Year You want to Verify : '))

if yearin % 100 == 0:
    if yearin % 400 == 0:
        print("Yes a Leap Year")
    else:
        print("Not a Leap Year")
elif yearin % 4 == 0:
    if yearin %  100 != 0:
        print("Yes a leap Year")
    else:
        print("Not a leap Year")
else:
    print("Not a Leap Year")


