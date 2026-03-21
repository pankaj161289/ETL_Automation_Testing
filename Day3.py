# Q1 : Write a function that does not return but prints the maximun number from the list

# NumList1 = [10, 3, 6, 2, 8, 15, 4]
# def getMaximumNumber(NumList):
#     maxNum = NumList[0]
#     for num in NumList:
#         if num > maxNum:
#             maxNum = num
#     print("Maximum number in the list is :", maxNum)

# getMaximumNumber(NumList1)

# print("---------------------------------------------------")

# NumList2 = [35, 40, 16, 12, 80, 15, 4]
# getMaximumNumber(NumList2)


#Q2 : Write a function to find the maximun number in the list and find the square of that number and return it.
# NumList1 = [10, 3, 6, 2, 8, 15, 4]
# def getMaximumNumberSquare(NumList):
#     maxNum = NumList[0]
#     for num in NumList:
#         if num > maxNum:
#             maxNum = num
#     return maxNum * maxNum

# print(getMaximumNumberSquare(NumList1))
# result1 = getMaximumNumberSquare(NumList1)
# print("Square of maximum number in the list is :", result1)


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

print(getPrimeNumbers(20))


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