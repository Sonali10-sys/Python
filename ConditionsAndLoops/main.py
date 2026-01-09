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

for i in range(1, 11):
    print(i)

num = int(input("Enter number for its multiplication : "))
for i in range(1,11):
    print(f"{num} X {i}  = ",num*i)

sum = 0
for i in range(1, 101):
    sum += i
print(sum)

for i in range(1,5):
    print("*"*i)
    i+=1

i=0
while(i<=10):
    print(i)
    i+=1

corr_pass = "sona"
password = input("enter pass : ")
while(password != corr_pass):
    password = input("enter pass : ")
print("correct password")

num = int(input("Enter number to reverse"))
reverse = 0
while(num > 0):
    digit = num%10
    reverse = reverse * 10 + digit
    num = num // 10

print(reverse)

for i in range(1,11):
    if i == 7:
        break
    print(i)
    i+=1

for i in range(1,11):
    if i != 5:
        print(i)
        i+=1


for i in range(1,11):
    if i == 5:
        continue
    print(i)
    i+=1



