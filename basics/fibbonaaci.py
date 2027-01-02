#Print the Fibonacci series up to n terms.
num=int(input("how many iterations to print"))
a=0
b=1
for i in range(0,num+1):
    c=a+b
    a=b
    b=c
    print(c)