name = "Sonali Agrahari"
print(name[0])
print(name[-1])
print(len(name))

print("Hello","World")

text="Python Programming"
# print(text[0:6])
print(text[-6:])
print(text[::2])
print(text[::-1])

n = 123456
reverse = 0
while n > 0 :
    d = n % 10
    reverse = reverse * 10 + d
    n = n//10
print(reverse)

s1 = " i love python programming "
print(s1)
print(s1.strip())
print(s1.title())
print(s1.count('o'))
print("1234abc".isalnum())

name = "John"
age = "25"
print(f"My name is {name} and I am {age} years old.")
print("My name is {} and I am {} years old.".format(name, age))


s2 = "Coding in Python is fun"
v = ['a','e','i','o','u']
print(s2.replace("fun", "awesome"))
print(s2.find("Python"))
print(s2.index("Python"))
print(s2.upper())

count=0
for i in s2:
    if i in v:
        count+=1
print(count)



s3 = input("enter : ")
if s3 == s3[::-1]:
    print("Palindrome")
else:
    print("not a palindrome")
