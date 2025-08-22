#Comparing two numbers to see which is big
print("Enter your first number")
num1 = int(input())
print("Enter your second number")
num2 = int(input()) 

if num1 > num2:
    print("The number", num1 , "is the biggest")

elif num2 > num1:
    print("The number", num2 , "is the biggest")

else:
    print("Both numbers are equal.")