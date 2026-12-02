# num = input("Enter a number: ")

# print(num + 10)



# num = input("Enter a number: ")
# num = int(num)

# print(num + 10, "\n")


# num = int(input("Enter a number: "))

# print(num + 10)


# num = int(input("Enter a number: "))

# print(num + 10)





# x = 2

# if x > 5
#   print(x)



# name = 'Linda'

# if name == 'Linda'
#   print(f"Hello {name}!")



# namne = Linda


# num = int(input("Number: "))
# result = 10 / num


# number = int("abc")



# number1 = int(input("Enter a number1: "))
# number2 = int(input("Enter a number2: "))

# result = number1 / number2

# print(result)



# try .. except

# try:
#   number1 = int(input("Enter a number1: "))
#   number2 = int(input("Enter a number2: "))

#   result = number1 / number2

#   print(result)
# except:
#   print("Something went wrong")




# for i in range(10 ** 10):
#   print(i)



# try:
#   for i in range(10 ** 10):
#     print(i)
# except:
#   print("Something went wrong")






# try:
#   for i in range(10 ** 10):
#     print(i)
# except:
#   print("Something went wrong")

# for i in range(10 ** 15):
#   print("After exception")
  




# try:
#   number1 = input("Enter a number1: ")
#   number2 = input("Enter a number2: ")

#   number1 = int(number1) if '.' not in number1 else float(number1)
#   number2 = int(number2) if '.' not in number2 else float(number2)

#   result = number1 / number2

#   print(result)
# except ZeroDivisionError:
#   print("You can't divide by zero")
# except ValueError:
#   print("Please enter a valid number")





# try:
#   number1 = eval(input("Enter a number1: "))
#   number2 = eval(input("Enter a number2: "))

#   result = number1 / number2

#   print(result)
# except ZeroDivisionError:
#   print("You can't divide by zero")
# except (ValueError, SyntaxError, NameError):
#   print("Please enter a valid number")





# try:
#   number1 = eval(input("Enter a number1: "))
#   number2 = eval(input("Enter a number2: "))

#   open('data.txt')

#   result = number1 / number2

#   print(result)
# except ZeroDivisionError:
#   print("You can't divide by zero")
# except (ValueError, SyntaxError, NameError):
#   print("Please enter a valid number")
# except Exception as e:
#   print(e)





# try:
#   number1 = eval(input("Enter a number1: "))
#   number2 = eval(input("Enter a number2: "))

#   # open('data.txt')

#   result = number1 / number2

#   print(result)
# except Exception as e:
#   print(e)
# except ZeroDivisionError:
#   print("You can't divide by zero")
# except (ValueError, SyntaxError, NameError):
#   print("Please enter a valid number")


# print("OK!")
# print("OK!")
# print("OK!")





# raise

# arr = [1, 2, 3, 4, 5, 6, 7, 0]

# for i in arr:
#   if i == 0:
#     raise ValueError("Zero is not allowed")




# try:
#   arr = [1, 2, 3, 4, 5, 6, 7, 0]

#   for i in arr:
#     if i == 0:
#       raise ValueError("Zero is not allowed")
# except ValueError as e:
#   print(e)






# else და finally

# # else

# try:
#   number1 = eval(input("Enter a number1: "))
#   number2 = eval(input("Enter a number2: "))

#   result = number1 / number2

#   print(result)
# except Exception as e:
#   print(e)
# else:
#   print("Everything is fine")




# finally

# try:
#   number1 = eval(input("Enter a number1: "))
#   number2 = eval(input("Enter a number2: "))

#   result = number1 / number2
# except Exception as e:
#   print(e)
# else:
#   print("Everything is fine")
# finally:
#   print(result)
#   print("The code is done")





# raise from

# try:
#   raise ArithmeticError("Something went wrong") from ZeroDivisionError("Divided by zero")
# except ArithmeticError as e:
#   # print(e)
#   print(e.__cause__)




try:
  number1 = input("Enter a number1: ")
  number2 = input("Enter a number2: ")

  number1 = int(number1) if '.' not in number1 else float(number1)
  number2 = int(number2) if '.' not in number2 else float(number2)

  result = number1 / number2

  print(result)
except ZeroDivisionError:
  print("You can't divide by zero")
except ValueError:
  print("Please enter a valid number")