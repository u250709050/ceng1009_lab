# def readposint():
#     while True:
#         text = input("Enter a positive integer: ")
#         try:
#             n=int(text)
#             if n>0:
#                 return n
#             else:
#                 print(n,"is not a positive integer")
#         except ValueError:
#                 print(n,"is not a positive integer,try again!")
# number=readposint()
# print("The number you entered is",number)

# def calculate(text):
#     parts=text.split()
#     if len(parts)!=3:
#         return "Hatalı ifade"
#     op= parts[1]
#     try:
#         a=float(parts[0])
#         b=float(parts[2])
#         if op=="+":
#             return a+b
#         elif op=="-":
#             return a-b
#         elif op=="*":
#             return a*b
#         elif op=="/":
#             return  a/b
#         else:
#             return "Bilinmeyen işlem"
#     except ValueError:
#         return "Not a number"
#     except ZeroDivisionError:
#         return "You can't divide by zero"
#     return result
# while True:
#     text=input("operation (to quit press q)")
#     if text== "q":
#         break
#     print(calculate(text))


# def divide(a,b):
#     try:
#         print("program is starting")
#         result= a/b
#         print("the result is",result)
#     except ZeroDivisionError:
#         print("you cannot make zero division!")
#     print("program is finished")
#
# divide(2,3)
# divide(8,4)

# def process(data,index):
#     try:
#         value = data[index]
#         result= 100/value
#     except IndexError:
#         print("index out of range")
#     except ZeroDivisionError:
#         print("you can't divide by zero")
#     else:
#         print("Result",result)
#     finally:
#         print("the process is done")
#
# numbers = [2,6,9]
# process(numbers,0)
# process(numbers,1)
# process(numbers,8)


# prices = {"elma": 10, "muz": 15, "armut": 20}
# cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
#
# def totalCost(prices,cart):
#     total = 0
#     for item in cart:
#         try:
#             quantity=int(cart[item])
#             total= total+ prices[item] *quantity
#         except ValueError:
#             print("Invalid cart item")
#         except KeyError:
#             print("the key is not found")
#         return total
# print("total cost is",totalCost(prices,cart))


