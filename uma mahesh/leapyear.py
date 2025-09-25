#program to check whether a given is the year is a leap year or not:
year = int(input)("enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):

    print(year, "is a Leap year")
#else:
    print,"is not a Leap year")