# def combine_lists(list1, list2):
#     combined = list1 +list2
#     print(combined)
# list1 = [1, 2, 3, 4]
# list2 = ["Red", "Green", "Black"]
# combine_lists(list1, list2)


# def print_common_elements(list1,list2):
#     for elem in list1:
#         if elem in list2:
#             print(elem)
#
# a =[1,2,3,4,5]
# b = [4,5,6,7,8,9]
# print_common_elements(a,b)

# def check_palindrome(a_list):
#     reversed_list = []
#     for elem in a_list:
#         reversed_list.insert(0, elem)
#     if a_list == reversed_list:
#         print("Palindrome")
#     else :
#         print("Not Palindrome")
# a = [1, 2, 3, 2,1]
# b = [4,5,6]
# check_palindrome(a)
# check_palindrome(b)


# def second_largest(arr):
#     largest = max(arr)
#     second = None
#     for elem in arr:
#         if elem != largest:
#             if second == None or elem > second:
#                 second = elem
#
#     return second
# print(second_largest([1,2,3,4,5]))



# def filter_range(lst):
#     result = []
#     for item in lst:
#         if 10<= item <= 50:
#             result.append(item)
#
#     return result
# a = [5,10,25,50,51,33,8]
# print(filter_range(a))


# def string(s1,s2):
#     result = ""
#     for x in range(len(s1)):
#         result += s1[x]+s2[x]
#     return result
# print(string("123","456"))

# def factorial(n):
#     result =1
#     for i in range(1,n+1):
#         result *= i
#     return result
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total += factorial(int(digit))
#     return total == n
# print(isStrong(10))


# passed = 0
# failed = 0
# total = 0
# count = 0
# score = int(input("enter score: "))
# while score != -1:
#     if score >= 60:
#         passed = passed + 1
#     else:
#         failed = failed + 1
#     total = total + score
#     count = count + 1
#     score = int(input("enter score: "))
#
# print("passed:", passed)
# print("failed:", failed)
# if count == 0:
#     print("no scores entered")
# else:
#     print("avareage score:", total/count)

# def modify(x, numbers):
#     x += 5
#     numbers[0] = x
#     numbers.append(x * 2)
#     return x
# a = 3
# list1 = [1, 2, 3]
# list2 = list1
# list3 = list1[:]
# b = modify(a, list1)
# list2[1] = a + b
# list3.append(b)
# print(a, b)
# print(list1)
# print(list2)
# print(list3)

