# Date: 28th December, 2025 (Day-3)
# Topic: Introduction to Python programming language contd ..

# Q1 : Write a function that does not return but prints the maximun number from the list

NumList1 = [10, 3, 6, 2, 8, 15, 4]
def getMaximumNumber(NumList):
    maxNum = NumList[0]
    for num in NumList:
        if num > maxNum:
            maxNum = num
    print("Maximum number in the list is :", maxNum)

getMaximumNumber(NumList1)


NumList2 = [35, 40, 16, 12, 80, 15, 4]
getMaximumNumber(NumList2)


NumList3 = [10, 3, 6, 2, 18, 125, 4]
def getMaxiumunNumberUsingIndex(NumList):
    maxNum = NumList[0]
    size = len(NumList)
    for i in range (0, size, 1):
        if NumList[i] > maxNum:
            maxNum = NumList[i]
    print("Maximum number in the list is :", maxNum)

getMaxiumunNumberUsingIndex(NumList3)


print("---------------------------------------------------")




# Q2 : Write a function to find the maximun number in the list and find the square of that number and return it.
NumList1 = [10, 3, 6, 2, 8, 15, 4]
def getMaximumNumberSquare(NumList):
    maxNum = NumList[0]
    for num in NumList:
        if num > maxNum:
            maxNum = num
    return maxNum * maxNum

print(getMaximumNumberSquare(NumList1))
result1 = getMaximumNumberSquare(NumList1)
print("Square of maximum number in the list is :", result1)


# Q3: Write a function to return a list of all the prime numbers between 1 to n (n is an integer input to the function)
def getPrimeNumbers(number):
    prime_list = []
    for num in range (1, number+1, 1):
        factor_count = 0
        for num1 in range (1, num+1, 1):
            if num % num1 == 0:
                factor_count = factor_count+1
        if factor_count == 2:
            prime_list.append(num)
    return prime_list

print("Prime numbers between 1 and 20 are :", getPrimeNumbers(20))

print("Prime numbers between 1 and 30 are :", getPrimeNumbers(30))


print("---------------------------------------------------")
def getPrimeNumbers(n):
    primes = []
    for num in range(2, n + 1):
        for i in range(2, num):
            if num % i == 0:
                break
        else:
            primes.append(num)
    return primes

print(getPrimeNumbers(20))

# Strings in Python
str1 = "Hello, World!"
print(str1)
print(type(str1))

print("A")
print(type("A"))
print(ord("A"))  # ASCII value of A

# Get every character in the string
for char in str1:
    print(char)


# Get every character in the string using index
for i in range(0, len(str1), 1):
    print(str1[i])


# String Functions
str2 = "Python Programming"
print(str2.upper())  # Convert to uppercase
print(str2.lower())  # Convert to lowercase
print(str2.capitalize())  # Convert to title case
print(str2.title())  # Convert to title case
print(str2.count("o"))  # Count occurrences of 'o'
print(str2.find("Pro"))  # Find index of substring "Pro"
# print(str2.replace("Python", "Java"))  # Replace "Python" with "Java"
print(str2.split())  # Split string into a list of words
print(str2.split("o"))  # Split string by 'o'

# String Slicing
print(str2[0:6])  # Get substring from index 0 to 5
print(str2[7:18])  # Get substring from index 7 to 17
print(str2[:6])  # Get substring from start to index 5
print(str2[7:])  # Get substring from index 7 to end

str3 = "ETL QA Labs"
print(str3[7:0:-1])  # Get substring in reverse from index 7 to 1
print(str3[::-1])  # Get the entire string in reverse

# String Splitting
str4 = "pankaj.b.tripathi@accenture.com"
name = str4.split("@")[0]  # Split email into username and domain
domain = str4.split("@")[1]  # Get the domain part
print("Username:", name)
print("Domain:", domain)


# Q5: Etract the Username and Domain from the email address and print them separately
email_list = ["pankaj.b.tripathi@accenture.com", "john.doe@gmail.com"] # List of email addresses


for email in email_list:
    username = email.split("@")[0]
    domain = email.split("@")[1]
    print("Email:", email)
    print("Username:", username)
    print("Domain:", domain)
    print("-----------------------------")


# def extract_username_domain(email):
#     username = email.split("@")[0]
#     domain = email.split("@")[1]
#     return username, domain
# extract_username_domain(email_list)


# Q6: Extract the Firstname from the email address and print them separately
def getFirstName(email_list):
    first_names = []
    for email in email_list:
        username = email.split("@")[0]
        first_name = username.split(".")[0]
        first_names.append(first_name)
    return first_names

print(getFirstName(email_list))


# Q7: Given a list how to count the number if times a particular element is present in the list
my_list = [1, 2, 3, 2, 4, 2, 1]
element_to_count = 1

# Way-1
count = my_list.count(element_to_count)
print(f"The element {element_to_count} is present {count} times in the list.")

# Way-2
def countElementInList(lst, element):
    count = lst.count(element)
    return count

print(countElementInList(my_list, element_to_count))

# Way-3
def countElementInList(lst):
    element_count = {}
    for element in lst:
        if element in element_count:
            element_count[element] += 1
        else:
            element_count[element] = 1
    return element_count

print(countElementInList(my_list))

# Q7a: Given a list how to get duplicate elements is present in the list
def getDuplicateElements(lst):
    element_count = {}
    for element in lst:
        if element in element_count:
            element_count[element] += 1
        else:
            element_count[element] = 1
    duplicates = {element: count for element, count in element_count.items() if count > 1} # To get duplicate elements
    # duplicates = {element: count for element, count in element_count.items() if count == 1} # To get unique elements
    return duplicates

print(getDuplicateElements(my_list))

# Q8: How to return a substring which starts from 'Q' and ends with 'B'
str5 = "ETL QA LABS"
start_index = str5.find('Q')
end_index = str5.find('B')

print(str5[start_index:end_index+1:1])

# Q9: Get all duplicates from the list without using  dictionary
list1 = [1, 2, 3, 2, 4, 2, 1]

def getDuplicates(lst):
    duplicates = []
    for element in lst:
        if lst.count(element) > 1 and element not in duplicates:
            duplicates.append(element)
    return duplicates
print(getDuplicates(list1))


def getDuplicates(lst):
    duplicates = set()  # Using a set to store duplicates to avoid duplicates in the result
    for element in lst:
        if lst.count(element) > 1 and element not in duplicates:
            duplicates.add(element)
    return duplicates
print(getDuplicates(list1))

