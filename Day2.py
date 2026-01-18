# name_of_student = "Ram"
# print(name_of_student)

# type_of_student = type(name_of_student)
# print(type_of_student)


# #List
# name_of_students = ["Ram", "Shyam", "Mohan", "Sohan"]
# print(name_of_students)
# print(type(name_of_students))

# print(name_of_students[0])  #Accessing 1st element from the list   
# print(name_of_students[1])  #Accessing 2nd element from the list  
# print(name_of_students[2])  #Accessing 3rd element from the list  
# print(name_of_students[3])  #Accessing 4th element from the list  

# #Way-1 of printing the value and type
# print("First element is :", name_of_students[0]," and type of variable is :", type(name_of_students[0]))

# #Way-2 of printing the value and type using f string
# print(f"First element is : {name_of_students[0]} and type of variable is : {type(name_of_students[0])}")

# size = len(name_of_students)  #gives length of the list
# print("Length of the list is :", size)


# print(f"last element of the list is : {name_of_students[size-1]}")

# #Add an element to the list
# name_of_students.append("Dinesh")
# print("After adding an element to the list :", name_of_students)
# print("Length of the list after adding an element is :", len(name_of_students))

# #Update an element in the list
# name_of_students[2] = "Ramesh"
# print("After updating an element in the list :", name_of_students)

# #Remove an element from the list
# print("Before removing an element from the list :", name_of_students)
# name_of_students.remove("Sohan")
# print("After removing an element from the list :", name_of_students)


# #Tuple
# name_of_countries = ("India", "USA", "UK", "Australia","India", "USA", "UK", "Australia","India")
# print(name_of_countries)
# print(type(name_of_countries))

# print(f"values are : {name_of_countries} and type is : {type(name_of_countries)}")


# #Functions/Methods
# country_count = name_of_countries.count("India") #gives count of the element in the tuple
# print("Count of India in the tuple is :", country_count)


# #Set
name_of_fruits = {"Apple", "Banana", "Mango", "Orange", "Apple"}
print(f"values of the set are : {name_of_fruits} and type is : {type(name_of_fruits)}")
# #Note: Set does not allow duplicate values, so "Apple" is printed only once

# # for ele in range(0,11,1):
# #     print(ele)

# for ele in name_of_fruits:
#     print(ele)

# print("-------------------")
# for ele in name_of_fruits:
#     print(ele)

# Other Key Functions in Set Data Type -
name_of_fruits.add("Grapes")  #Adding an element to the set
print("After adding an element to the set :", name_of_fruits)

name_of_fruits.remove("Banana")  #Removing an element from the set
print("After removing an element from the set :", name_of_fruits)

name_of_fruits.pop()  #Removes a random element from the set
print("After popping an element from the set :", name_of_fruits)





