#Write a program to check whether a number is prime.
num=int(input("enter a number "))
count=0
for i in range(1,num+1):
    if(num%i==0):
        count+=1
if(count>2):
    print("the number is not prime")
else:
    print("the number is prime")