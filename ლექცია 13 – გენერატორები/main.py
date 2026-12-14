# წინა ლექციის მასალის გამეორება

# ჩაკეტვა – Closure

# რას აკეთებს ეს კოდი?

# სტანდარტული ფუნქცია
# def counter():
#   count = 0

#   print("Counter Function")

#   count += 1

#   return count


# # ==================
# print(counter())
# print(counter())
# print(counter())
# print(counter())
# print(counter())




# ჩაკეტვა – Closure
# def make_counter():
#   count = 0

#   def counter():
#     nonlocal count
    
#     count += 1

#     return count

#   return counter


# # ==============
# counter1 = make_counter()

# print(counter1())
# print(counter1())
# print(counter1())
# print(counter1())
# print(counter1())




# დეკორატორი
# def my_decorator(func):
#   def wrapper():
#     print("Before function")
#     func()
#     print("After function")

#   return wrapper


# @my_decorator
# def print_hello():
#   print("Hello")
#   print("How are you?")


# @my_decorator
# def sum():
#   print(2 + 3)


# # ==============
# print_hello()

# print()

# sum()

# print()



# # იგივეა რაც @my_decorator, ოღონდ @my_decorator დავაკომენტაროთ ან მოვაცილოთ ფუნქციის ზემოდან
# # print_hello = my_decorator(print_hello)
# # print_hello()




# from time import time, sleep

# def timer(func):
#   def wrapper(*args, **kwargs):
#     start_time = time()
#     result = func(*args, **kwargs)
#     end_time = time()

#     print(f"Function {func.__name__} took {end_time - start_time:.2f} seconds")

#     return result   # რა ბრუნდება result-ში? -> None

#   return wrapper


# @timer
# def calculate_sum(a, b):
#   sleep(2)

#   print(a + b)


# # =================
# calculate_sum(2, 3)





# def logger(func):
#   def wrapper(*args, **kwargs):
#     print(f"Function '{func.__name__}' was called")
#     print("Args:", args)
#     print("Kwargs:", kwargs)

#     return func(*args, **kwargs)


#   return wrapper


# @logger
# def calculate_sum(a, b, operation):
#   print(a + b)



# # =================
# calculate_sum(2, 3, operation='add')




# from functools import wraps

# def repeat(times=3):
#   def decorator(func):
#     # @wraps(func)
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




# ფუნქციის მუშაობის დრო
# გარკვეული ფუნქციის შესრულებისთვის საჭიროა 2 წამი
# ზოგისთვის 3 წამი...

# from time import time, sleep

# def timer(performance_time=2):
#   def decorator(func):
#     def wrapper(*args, **kwargs):
#       start_time = time()
#       result = func(*args, **kwargs)
#       end_time = time()

#       execution_time = end_time - start_time

#       print(f"Function {func.__name__} took {execution_time} seconds")

#       if execution_time > performance_time:
#         print("The function took a long time")

#       return result

#     return wrapper

#   return decorator


# @timer()
# def divide(a, b):
#   sleep(2)
#   # sleep(1)

#   return a / b


# @timer(performance_time=1)
# def modulus(a, b):
#   # sleep(1)

#   return a % b


# # ===============
# print(divide(10, 2), "\n")

# print(modulus(10, 5))






# =======================
#      გენერატორები
# =======================


# იტერატორი

# test_list = [10, 2, 6, 5, 8, 9]

# # for i in test_list:
# #   print(i)

# iter_list = iter(test_list)

# print(iter_list, "\n")

# i = next(iter_list)
# print(i)

# i = next(iter_list)
# print(i)

# print(next(iter_list))
# print(next(iter_list))
# print(next(iter_list))
# print(next(iter_list))

# # print(next(iter_list))    # StopIteration




# სულ სხვანაირად მუშაობს while.
# ამ შემთვევაში სიის ელემენტებს ინდექსებით მივმართავთ.

# test_list = [10, 2, 6, 5, 8, 9]

# i = 0

# while i < len(test_list):
#   print(test_list[i])

#   i += 1





# ფუნქცია-გენერატორი

# def generator_func(num):
#   while True:
#     if num < 1:
#       break

#     yield num

#     num -= 1


# # ================
# func = generator_func(5)
# print(func, "\n")

# print(next(func))
# print(next(func))
# print(next(func))
# print(next(func))
# print(next(func))

# print(next(func))     # StopIteration


# # for item in func:
# #   print(item)




# გამოვიყენოთ განფუთვა – `unpacking`

def generator_func(num):
  while True:
    if num < 1:
      break

    yield num

    num -= 1


# ================
func = generator_func(5)
print(func, "\n")

print(*func)
# print(*func)
print(list(func))