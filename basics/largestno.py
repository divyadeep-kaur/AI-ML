#WAP to print the largest of 3 numbers without using MAX()
num1=int(input("enter the first number "))
num2=int(input("enter the second number "))
num3=int(input("enter the third number "))
if(num1>num2 & num1>num3):
        print(num1," is the largest of 3 numbers")
elif(num2>num1 & num2>num3):
        print(num2," is the largest of 3 numbers")
else:
    print(num3," is the largest of 3 numbers ")
