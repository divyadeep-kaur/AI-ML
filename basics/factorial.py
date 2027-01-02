#Find the factorial of a number using a loop.
#num=7 ->> 7 X 6 X 5 X 4 X 3 X 2 X 1
num=int(input('enter a number'))
fact=1
for i in range(1,num+1):
    fact=fact*i
print("the factorial is ",fact)