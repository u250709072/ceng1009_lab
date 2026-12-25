# def divide(a,b):
#     try:
#         print("program is starting")
#         result = a/b
#         print("the result is ",result)
#     except ZeroDivisionError:
#         print("you can not make zero division")
#     print("program is finished")
#
# divide(10,4)
# divide(5,0)

# def readposint():
#     while True:
#         text = input("enter a positive integer: ")
#         try:
#             num = int(text)
#             if num > 0:
#                 return num
#             else:
#                 print(num, "is not a positive integer")
#         except ValueError:
#             print(text, "is not an integer,try again")
#
# number = readposint()
# print("the number you entered:" ,number)


# def calculate(text):
#     parts = text.split()
#     if len(parts) != 3:
#         return "hatalı ifade"
#     op = parts[1]
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#         if op == "+":
#             result = a + b
#         elif op == "-":
#             result = a - b
#         elif op == "*":
#             result = a * b
#         elif op == "/":
#             result = a / b
#         else:
#             return "bilinmeyen işlem"
#     except ValueError:
#         return " not a number"
#     except ZeroDivisionError:
#         return" you can't divide by zero"
#     return result
#
# while True:
#     text = input("operation(to quit press q) ")
#     if text == "q":
#         break
#     print(calculate(text))

# def process(data,index):
#     try:
#         value=data[index]
#         result = 100/value
#     except IndexError:
#         print("index out of range")
#     except ZeroDivisionError:
#         print("you can't divide by zero")
#     else:
#         print("result:",result)
#     finally:
#         print("the program ens")
# nums = [4,0,5]
# process(nums,0)
# process(nums,1)
# process(nums,2)


# prices = {"elma": 10, "muz": 15, "armut": 20}
# cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
#
# def totalCost(prices,cart):
#     total = 0
#     for key in cart:
#         try:
#             quantity = int(cart[key])
#             total = total + prices[key] * quantity
#         except ValueError:
#             print("Invalid cart entry")
#         except KeyError:
#             print("the key is not found")
#     return total
# print("total cost is :" , totalCost(prices,cart))

# def c(x):
#     print("c başladı")
#     result = 10 // x
#     print("c bitti")
#     return result
# def b(x):
#     print("b başladı")
#     value = c(x)
#     print("b bitti")
#     return value
# def a(x):
#     try:
#         print("a başladı")
#         v = b(x)
#         print("Sonuç:", v)
#     except ZeroDivisionError:
#         print("a hatayı yakaladı")
#         print("a bitti")
# a(2)
# print("---")
# a(0)

