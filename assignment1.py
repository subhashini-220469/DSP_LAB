#1. write a python program to display the current date and time

from datetime import datetime
cur_date=datetime.now()
print(f"date:{cur_date}")

"""2. Write a Python program that accepts the user&#39;s first and last name and prints them in reverse
order with a space between them."""

f_name=input("enter first name")
l_name=input("enter last name")
print(f"rev of f_name:{f_name[::-1]}")
print(f"rev of l_name:{l_name[::-1]}")
print(l_name,f_name)

#3. Write a Python program that accepts an integer (n) and computes the value of n+nn+nnn

n=int(input("enter the number"))
equ=(n)+(n*n)+(n*n*n)
print(f"value of the equation is :{equ}") 

"""4. Write a Python program to calculate the sum of three given numbers. If the values are equal,
return three times their sum."""

num1=float(input("enter num1:"))
num2=float(input("enter num2:"))
num3=float(input("enter num3:"))
sum=num1+num2+num3
if num1==num2==num3:
    print(f"sum 3 times of 3 numbers is:{(3*sum)}")
else:
    print("numbers are not equal")

#5. Write a Python program to solve (x + y) * (x + y).

x=int(input("enter x value"))
y=int(input("enter y value"))
equ=(x+y)*(x+y)
print(f"value of the equation is :{equ}") 

"""5. Write a Python program to compute the future value of a specified principal amount, rate of
interest, and number of years."""

p=float(input("enter the amount"))
r=float(input("enter rate of intrest"))
t=float(input("enter time period"))
si=(p*t*r)/100
print("future value :",si) 

#7. Write a Python program to parse a string to float or integer.

n=input("enter any string")
print(f"type of n:{type(n)}")
print(f"float:{float(n)}")
print(f"int:{int(float(n))}")

#8.write a python program to calculate the sum of n positive numbers
n=int(input("enter n value"))
sum=0
for i in range(0,n+1):
    sum=sum+i
print("sum",sum)

#9. Write a Python program to calculate sum of digits of a number.

n=input("enter n value")
sum_of_digits=0
for i in n:
    sum_of_digits+=int(i)
print("sum",sum_of_digits)


#10. Write a  Python program to get the ASCII value of a character.

char=input("enter any character")
print(f"ascii value of given char:{ord(char)}")

#11. Write a Python program to check whether a string is numeric.

str=input("enter any string:")
if str.isnumeric():
    print("string is numeric")
else:
    print("string is not numeric")


#12. Print a rectangle Pattern with 5 rows and 3 columns of stars.

for i in range(5):
    for j in range(3):
       print("*",end=" ")
    print()


"""13. Write a program which will find all such numbers which are divisible by 7 but are not a multiple
of 5, between 2000 and 3200 (both included)."""

for i in range(2000,3201):
    if (i%7==0 and i%5!=0):
        print(i)

"""14. Write a program that calculates and prints the value according to the given formula:
Q = Square root of [(2 * C * D)/H]
Following are the fixed values of C and H:
C is 50. H is 30. D is the variable whose values should be input to your program in a comma-
separated sequence.
Example
Let us assume the following comma separated input sequence is given to the program:
100,150,180
The output of the program should be: 18,22,24
Hints:
If the output received is in decimal form, it should be rounded off to its nearest value (for
example, if the output received is 26.0, it should be printed as 26)
In case of input data being supplied to the question, it should be assumed to be a console input.
"""
import math
C=50
H=30
D_values=input("enter the numbers seperated with comma")
D_list=D_values.split(',')

result = []
for D in D_list:
    r = math.sqrt((2 * C * int(D)) / H)
    result.append(str(round(r)))
print(','.join(result))


"""15. Write a program to print a right angle triangle with alphabets.(instead of ‘*’, Alphabet).
Hint: How to do it for
***
**
*
"""
s=64
for i in range(5,0,-1):
    for j in range(i):
        s=s+1
        print(char(s),end=" ")
    print(" ")

