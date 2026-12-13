# ჩადგმული ფუნქციები – Nested Functions

# def outer():
#   print("Outer Function")


#   def inner():
#     print("Inner Function")



# # =============
# outer()





# def outer():
#   print("Outer Function")


#   def inner():
#     print("Inner Function")


#   inner()



# # =============
# outer()







# def outer():
#   print("Outer Function")


#   def inner():
#     return "Inner Function"


#   inner()



# # =============
# outer()

# print(outer())







# def outer():
#   print("Outer Function")


#   def inner():
#     return "Inner Function"


#   return inner()



# # =============
# print(outer())






# LEGB – Local, Enclosing, Global, Built-in

# def outer():
#   print("Outer Function")


#   def inner():
#     print("Inner Function")


#   inner()



# # =============
# x = "Global Variable"

# outer()

# print(x)





# ახლა იგივე ცვლადი შექვმნათ ორივე ფუნქციაში.

# def outer():
#   x = "Enclosing Variable"
#   print(x)
  
#   # print("Outer Function")


#   def inner():
#     x = 'Local Variable'
#     print(x)

#     # print("Inner Function")


#   inner()



# # =============
# x = "Global Variable"

# outer()

# print(x)






# inner() ფუნქციაში დავაკომენტაროთ x = "Local Variable"

# def outer():
#   # x = "Enclosing Variable"
#   print(x)
  
#   # print("Outer Function")


#   def inner():
#     # x = 'Local Variable'
#     print(x)

#     # print("Inner Function")


#   inner()



# # =============
# x = "Global Variable"

# outer()

# print(x)



# nonlocal

# def outer():
#   x = 'Enclosing Varible'
#   print(x)
  

#   def inner():
#     # x += 'Hello'    # UnboundLocalError: cannot access local variable 'x' where it is not associated with a value

#     # nonlocal x
#     global x
#     x += ' Hello'

#     print(x)
    

#   inner()



# # =============
# x = "Global Variable"

# outer()

# print(x)






# closure – ჩაკეტვა

# სტანდარტული ფუნქციის გამოძახების მაგალითი

# def counter():
#   count = 0

#   print("conter function")

#   count += 1

#   return count


# # ================
# print(counter())
# print(counter())
# print(counter())

# # print(count)    # NameError: name 'count' is not defined. Did you mean: 'counter'?




# გამოვიყენოთ ჩაკეტვა – Closure

# def make_counter():
#   count = 0


#   def counter():
#     nonlocal count

#     count += 1

#     return count


#   return counter



# # ================
# counter1 = make_counter()

# print(counter1)
# print(counter1())
# print(counter1())
# print(counter1())
# print(counter1())
# print(counter1())




# def make_multiplier(factor):
#   def multiplier(x):
#     return x * factor     # 'factor' is remembered


#   return multiplier



# # =================
# double = make_multiplier(2)
# triple = make_multiplier(3)

# print(double(5))      # 10
# print(triple(5))      # 15





# # ჩაკეტვა – closure დაწვრილებით

# def func1():
#   a, b, c = 1, "line", [1, 2, 3]


#   def func2():
#     nonlocal a, b

#     c.append(4)
#     a += 1
#     b += " " + str(a)

#     return a, b, c


#   return func2



# # ================
# a = func1()





# # იგივე გავაკეთოთ  make_multiplier() ფუნქციისთვის

# def make_multiplier(factor):
#   def multiplier(x):
#     return x * factor     # 'factor' is remembered


#   return multiplier



# # =================
# double = make_multiplier(2)
# triple = make_multiplier(3)

# print(double(5))      # 10
# print(triple(5))      # 15





# დეკორატორი

# def my_decorator(func):
#   def wrapper():
#     print("Before function")

#     func()

#     print("After function")

#   return wrapper


# @my_decorator
# def say_hello():
#   print("Hello")
#   print("How are you?")



# # =================
# say_hello()





# რეალურად დეკორატორის გამოძახება ასეთი ხერხით ხდება

# def my_decorator(func):
#   def wrapper():
#     print("Before function")

#     func()

#     print("After function")

#   return wrapper


# def say_hello():
#   print("Hello")
#   print("How are you?")



# # =================
# say_hello = my_decorator(say_hello)
# say_hello()






# დავამატოთ კიდევ ერთი ფუნქცია და ზემოდან დავადოთ ახლად შექმნილი დეკორატორი

# def my_decorator(func):
#   def wrapper():
#     print("Before function")

#     func()

#     print("After function")

#   return wrapper


# @my_decorator
# def say_hello():
#   print("Hello")
#   print("How are you?")


# @my_decorator
# def calculate_sum():
#   print(2 + 3)



# # =================
# say_hello()

# print()

# calculate_sum()




# დეკორატორდ გადავცეთ პარამეტრი

# def my_decorator(func, speed):
#   def wrapper():
#     print("Before")

#     func()

#     print(f"After {speed}")

#   return wrapper


# def function():
#   print("Decorated function")



# # ==============
# function = my_decorator(function, 100)
# function()




# დავწეროთ ფუნწცია და დეკორატორები timer, logger

# from time import time, sleep

# def timer(func):
#   def wrapper(*args, **kwargs):
#     start_time = time()
#     reult = func(*args, **kwargs)
#     end_time = time()

#     print(f"Function {func.__name__} took {end_time - start_time:.2f} seconds")

#     return reult

#   return wrapper


# @timer
# def calculate_sum(a, b):
#   sleep(2)

#   print(a + b)


# # @timer
# # def calculate_sum():
# #   total = 0

# #   for i in range(10 ** 6):
# #     if i % 13 == 0:
# #       total += i

# #   print(total)



# # =================
# calculate_sum(2, 3)



# დავწეროთ ლოგირების დეკორატორი

# from time import time, sleep

# def timer(func):
#   def wrapper(*args, **kwargs):
#     start_time = time()
#     reult = func(*args, **kwargs)
#     end_time = time()

#     print(f"Function {func.__name__} took {end_time - start_time:.2f} seconds")

#     return reult

#   return wrapper


# def logger(func):
#   def wrapper(*args, **kwargs):
#     print(f"Function '{func.__name__}' was called")
#     print("Args:", args)
#     print("Kwrgs:", kwargs)

#     return func(*args, **kwargs)


#   return wrapper


# @logger
# def calculate_sum(a, b, operation):
#   print(a + b)



# # =================
# calculate_sum(2, 3, operation='add')





# დეკორატორს გადავცეთ პარამეტრ(ებ)ი

# def repeat(times=3):
#   def decorator(func):
#     def wrapper(*args, **kwargs):
#       for _ in range(times):
#         result = func(*args, **kwargs)

#       return result

#     return wrapper

#   return decorator


# # @repeat()
# @repeat(5)
# def say_hello():
#   print("Hello")


# # ===============
# say_hello()
# print(say_hello.__name__)






# metadata ===> @wraps

# def repeat(times=3):
#   def decorator(func):
#     def wrapper(*args, **kwargs):
#       for _ in range(times):
#         result = func(*args, **kwargs)

#       return result

#     return wrapper

#   return decorator


# @repeat(2)
# def say_hello():
#   print("Hello")


# # ===============
# say_hello()
# print(say_hello.__name__)




# docs (დოკუმენტ სტრიქონის) ბეჭდვა

# def repeat(times=3):
#   def decorator(func):
#     def wrapper(*args, **kwargs):
#       print(func.__doc__)
#       for _ in range(times):
#         result = func(*args, **kwargs)

#       return result

#     return wrapper

#   return decorator


# @repeat(2)
# def say_hello():
#   '''This function prints Hello'''

#   print("Hello")


# # ===============
# say_hello()
# print(say_hello.__name__)
# print(say_hello.__doc__)





# from functools import wraps

# def repeat(times=3):
#   def decorator(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#       for _ in range(times):
#         result = func(*args, **kwargs)

#       return result

#     return wrapper

#   return decorator


# @repeat(2)
# def say_hello():
#   '''This function prints Hello'''

#   print("Hello")


# # ===============
# say_hello()
# print("Name:", say_hello.__name__)
# print("Docs:", say_hello.__doc__)




from time import time, sleep

def timer(performance_time=2):
  def decorator(func):
    def wrapper(*args, **kwargs):
      start_time = time()
      result = func(*args, **kwargs)
      end_time = time()

      execution_time = end_time - start_time

      print(f"Function {func.__name__} took {execution_time} seconds")

      if execution_time > performance_time:
        print("The function took a long time")

      return result

    return wrapper

  return decorator


@timer()
def divide(a, b):
  sleep(2)
  # sleep(1)

  return a / b


@timer(performance_time=1)
def modulus(a, b):
  # sleep(1)

  return a % b


# ===============
print(divide(10, 2), "\n")

print(modulus(10, 5))