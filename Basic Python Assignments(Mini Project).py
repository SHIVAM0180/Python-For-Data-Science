# 1] Palidrom Number
a=input("Enter A Value :")
b=a[::-1]
if (b == a):
  print("Palidrom number")
else:
  print("not palidrom number")


# 3] Vowels Count Number

a=input("Enter A String : ")
v="aieouAEIOU"
count=0
for i in a:
    if i in v:
        count+=1
print("number of vowels : ",count)



# 4] Swap Two Numbers
a=int(input("Enter A Frist Number :"))
b=int(input("Enter A Second Number :"))

f=a
a=b
b=f

print("a is :", a)
print("b is :",b)



# 5] positive and negetive number

num=int(input("Enter A Number :"))

if num>0:
    print("Number Is Positive")
elif num<0:
    print("Number Is Negetive")
else:
    print("Number Is Zero")
    
    
      
# 6] even or odd number

num=int(input("Enter A number :"))

if (num % 2 == 0):
    print("Number IS Even")
else:
    print("Number IS Odd")
    
    

# 7] Two Number biggest proggram

a=int(input("Enter A Frist Number :"))
b=int(input("Enter A Second Number :"))

if (a>=b):
    print("A Is Bigger Than B")
else:
    print("B Is Bigger Than A")
    
    

# 8] Table Proggarm

table=int(input("Enter A Number Of Table :"))

for i in range(1,11):
    print(f"{table} * {i} = {table * i}")
    
    

# 9] Factoraial Of Numbers

n=int(input("Enter A number:"))
fact=1

for i in range(1,n+1):
    fact*=i
print(f"Fact of Number {n} is :{fact}")



# 10] Student Marks Report
a=int(input("Enter A 1st Marks :"))
b=int(input("Enter A 2st Marks :"))
c=int(input("Enter A 3st Marks :"))
d=int(input("Enter A 4st Marks :"))
e=int(input("Enter A 5st Marks :"))

sub=a+b+c+d+e
g=(sub*100)/500

if sub >= 450:
    print("A")
elif sub >= 400:
    print("B")
elif sub >= 350:
    print("C")
elif sub >= 300:
    print("D")
else:
    print("E")    
    
print("Total Sub of :",sub)
print("Percentage is :",g)



# 11] Mini Calcurator

num1=int(input("Enter A Frist Number :"))
num2=int(input("Enter A Second Number :"))

user_choise=input("Enter Operation(+,-,*,%,//,/,**) :")

if user_choise == "+":
    print("Sum Is :",num1 + num2)
elif user_choise == "-":
    print("Substraction Is :",num1 - num2)
elif user_choise == "*":
    print("Multipication Is :",num1 * num2)
elif user_choise == "%":
    print("Module Is :",num1 % num2)
elif user_choise == "//":
    print("Floor Division Is :",num1 // num2)
elif user_choise == "/":
    if num2 != 0:
        print("Divition Is :",num1 / num2)
    else:
        print("Not Divided Into 0")
elif user_choise == "**":
    print("Exponentiation Is :",num1 ** num2)
else:
    print("Invalid Operation !")

print("---------End---------") 


# 12] Time Watch Using Import

import time

seconds = int(input("Enter countdown seconds: "))

for i in range(seconds, 0, -1):
    print(i)
    time.sleep(1)

print("⏰ Time's up!")



# 13] Using While Loop Time Watch

import time

s=int(input("enter a number :"))

while s > 0:
    print(s)
    time.sleep(1)
    s -= 1
print("times uppp")



# 14] Guees The Number Game Using Import

import random
import time

print("Waiting For 3 Second For Playing This Game ")
s=3
for i in range(s,0,-1):
    print(i)
    time.sleep(1)
    
print("Let's Gooo")

num=random.randint(1,10)
attemp=0

while True:
    user_choise=int(input("Enter A Number :"))
    if user_choise == num:
        break
    elif user_choise <= num:
        attemp +=1
        print("you thinking a small number ")
    else:
        attemp +=1
        print("you thinking a big number ")

print(f"Total Attemp Is {attemp}")
print("--------Game Over--------")



# 15] Genrate A Random Password Using Import

import random
import string

pass_len=12
charvalues = string.digits + string.ascii_letters + string.punctuation

password=""
for i in range(pass_len):
    password += random.choice(charvalues)
    
print("your random password is :",password)



# 16] Leap Year 

year=int(input("enter a number :"))

if (year % 4 == 0 and year % 100 !=0) or (year % 400 == 0):
    print("leap year")
else:
    print("not a leap year")
    
    
    
# 17]  Sum Of 1+2+3=6

num=int(input("Enter A Number :"))
sum=0
for i in range(1,num+1):
    sum+=i
    print(sum)
print("Sub Is Is :",sum)