# Date: 21st December, 2025 (Day-1)
# Topic: Introduction to Python programming language 

# There are 3 ways of writing the code as below -

# 1) Procedural way 
print("Welcome to the world of Python programming!")
name = "Test User"
print(name)
print("--------------------------")

x=3;
y=4;
sum=x+y
print(sum)

print("*** Next concepts ***")
# 2) Functional way
def welcome():
    print("Welcome to the world of Python programming!")
    name = "Test_User"
    age = 36
    print(name)
    print(age)
    print("Datatype of name is",type(name))
    print("Datatype of age is",type(age))


welcome()

print("*** Next concepts ***")
# 3) Object oriented way -
class DemoClass():
    def login(self):
        name = "Hi, welcome! I am able to login"
        print(name)

    def signoff(self):
        message = "Okay! It is time to signoff now,bye."
        print(message)

obj = DemoClass()
obj.login()
obj.signoff()


print("*** Next concepts ***")
## Control and looping statements

# If statement
country = "India"

if country == "India":
    print("You are in India")
else:
    print("You are not in India")


# elif statement
country = "Sri Lanka"

if country == "India":
    print("You are in India")
elif country == "USA":
    print("You are in USA")
elif country == "UK":
    print("You are in UK")
else:
    print("You are somewhere else")

## Looping statements

# for loop 
first_value = 1
last_value = 11
for num in range(first_value, last_value, 2):
    print(num)


for j in range (11,21):
    if j > 16:
        break
    print(j)


# while loop
count = 1
while count <= 50:
    print("Count is:", count)
    count += 1

# print 1 to 10 using while loop
num = 1
while num <= 10:
    print(num)
    num += 1

# print numbers from 10 to 1 using while loop
num = 10
while num >= 1:
    print(num)
    num -= 1
    