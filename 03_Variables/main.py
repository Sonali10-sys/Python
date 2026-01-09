age = 10
name = "Sonali"
cgpa = 9.8

Rule of defining variables in Python
Variable names must start with a-z, A-Z, _
Variables names can contain a-z, A-Z, numbers, _
Variables in python are case sensitive
Avoid using keyowrds in Python

PYTHON SUPPORTS SEVERAL BUILT-IN data-types
Integers - int
Float - float
String - str
Boolean - bool
Lists - Ordered, mutable collections
Dictionaries - key - value pairs
Tuples - Ordered , immutable collections
Sets - Unordered Collection of unique elements

name = "Sonali"
age = 25
height = 1.5
is_student = False
print(name, age, height, is_student)

food = input("Enter your fav food")
print(f"Wow! I also like {food}.")

i=1
while(i<= 10):
    print(2*i)
    i=i+1

sum = 100*(100+1) // 2
print(sum)

sum = 0
for i in range(1, 101):
    sum+=i
print(sum)

a = int(input("Enter a number : "))
if(a>0):
    print("Positive")
elif(a==0):
    print("Zero")
else:
    print("Negative")

age = int(input("Enter age : "))
if(age >= 18):
    print("vote")
else:
    print("not allowed")

num = int(input("enter number : "))
if(num%2==0):
    print("Even")
else:
    print("odd")

day = int(input("enter day number : "))
match day :
    case 1 :
        print("Sunday")
    case 2 :
        print("Monday")
    case 3 :
        print("Tuesday")
    case 4 :
        print("Wednesday")
    case 5 :
        print("Thursday")
    case 6 :
        print("Friday")
    case 7 :
        print("Saturday")


n1 = int(input("Enter number : "))
n2 = int(input("Enter another number : "))
op = input("Enter operation: ")
match op:
    case "+":
        print(n1+n2)
    case "-":
        print(n1-n2)
    case "*":
        print(n1*n2)
    case "/":
        print(n1/n2)
    case _ :
        print("Inalid operation")