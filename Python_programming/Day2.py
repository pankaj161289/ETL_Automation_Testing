# Date: 27th December, 2025 (Day-2)
# Topic: Introduction to Python programming language contd ..


name_of_student = "Ram"
print(name_of_student)

type_of_student = type(name_of_student)
print(type_of_student)


# List
name_of_students = ["Ram", "Shyam", "Mohan", "Sohan"]
print(name_of_students)
print(type(name_of_students))

print(name_of_students[0])  #Accessing 1st element from the list   
print(name_of_students[1])  #Accessing 2nd element from the list  
print(name_of_students[2])  #Accessing 3rd element from the list  
print(name_of_students[3])  #Accessing 4th element from the list  

# Way-1 of printing the value and type
print("First element is :", name_of_students[0]," and type of variable is :", type(name_of_students[0]))

# Way-2 of printing the value and type using f string
print(f"First element is : {name_of_students[0]} and type of variable is : {type(name_of_students[0])}")

size = len(name_of_students)  #gives length of the list
print("Length of the list is :", size)


print(f"last element of the list is : {name_of_students[size-1]}")

# Add an element to the list
name_of_students.append("Dinesh")
print("After adding an element to the list :", name_of_students)
print("Length of the list after adding an element is :", len(name_of_students))

# Update an element in the list
name_of_students[2] = "Ramesh"
print("After updating an element in the list :", name_of_students)

# Remove an element from the list
print("Before removing an element from the list :", name_of_students)
name_of_students.remove("Sohan")
print("After removing an element from the list :", name_of_students)


# Tuple
name_of_countries = ("India", "USA", "UK", "Australia","India", "USA", "UK", "Australia","India")
print(name_of_countries)
print(type(name_of_countries))

print(f"values are : {name_of_countries} and type is : {type(name_of_countries)}")


# Functions/Methods
country_count = name_of_countries.count("India") # gives count of the element in the tuple
print("Count of India in the tuple is :", country_count)


# Set
name_of_fruits = {"Apple", "Banana", "Mango", "Orange", "Apple"}
print(f"values of the set are : {name_of_fruits} and type is : {type(name_of_fruits)}")
#Note: Set does not allow duplicate values, so "Apple" is printed only once

for ele in range(0,11,1):
    print(ele)

for ele in name_of_fruits:
    print(ele)

print("-------------------")
for ele in name_of_fruits:
    print(ele)

# Other Key Functions in Set Data Type -
# Adding an element to the set
name_of_fruits.add("Grapes")  
print("After adding an element to the set :", name_of_fruits)

name_of_fruits.remove("Banana")  #Removing an element from the set
print("After removing an element from the set :", name_of_fruits)

name_of_fruits.pop()  #Removes a random element from the set
print("After popping an element from the set :", name_of_fruits)

# Union operator (|) in set
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
union_set = set1.union(set2)  #gives union of two sets
union_set = set1 | set2  #gives union of two sets using | operator
print("Union of set1 and set2 is :", union_set)

# Intersection operator (&) in set
intersection_set = set1.intersection(set2)  #gives intersection of two sets
intersection_set = set1 & set2  #gives intersection of two sets using & operator
print("Intersection of set1 and set2 is :", intersection_set)

# Difference operator (-) in set
difference_set = set1.difference(set2)  #gives difference of two sets
difference_set = set1 - set2  #gives difference of two sets using - operator
print("Difference of set1 and set2 is :", difference_set)

# Symmetric Difference operator in set
symmetric_difference_set = set1.symmetric_difference(set2)  #gives symmetric difference of two sets
print("Symmetric Difference of set1 and set2 is :", symmetric_difference_set)

# Boolean Data Type
country = "UK"
if country == "India":
    print("Country is India")
else:
    print("Country is not India")


# Dictionary
employees = {
    "emp1": {"name": "Ram", "age": 30, "city": "Delhi"},
    "emp2": {"name": "Shyam", "age": 25, "city": "Mumbai"},
    "emp3": {"name": "Mohan", "age": 28, "city": "Bangalore"}
}

print(f"Employees data is : {employees} and type is : {type(employees)}")

#Accessing data from the dictionary
print("Name of emp1 is :", employees["emp1"]["name"])
print("Age of emp2 is :", employees["emp2"]["age"])
print("City of emp3 is :", employees["emp3"]["city"])

#Get me all the keys and values from the dictionary
print(employees.keys())  #gives all the keys of the dictionary
print(employees.values())  #gives all the values of the dictionary

# Print key and corresponding value from the dictionary
for key in employees.keys():
    print(f"Key is : {key} and Value is : {employees[key]}")
    # print("--------------------")
    # print(f"{key} => {employees.get(key)}")


# Removing the items from the dictionary
print("Before removing emp2 from the dictionary :", employees)
employees.pop("emp2")  #removes emp2 from the dictionary
print("After removing emp2 from the dictionary :", employees)






