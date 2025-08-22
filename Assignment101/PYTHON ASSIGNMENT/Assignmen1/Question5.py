#checking for leap year
user_input = input("What year is this?")
user_year = int(user_input)

if user_year % 4 == 0:
    print(user_year, "is a leap year")

elif user_year % 4 != 0:
    print(user_year, "is not a leap year")