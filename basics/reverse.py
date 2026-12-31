#Reverse a number without converting it into a string.
num=int(input("enter a number ")) #341-->143
rev=0
while(num>0):
    digit=num%10 
    num=num//10
    rev=(rev*10)+digit
print(rev)
