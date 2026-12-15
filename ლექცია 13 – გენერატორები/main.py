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

# def generator_func(num):
#   while True:
#     if num < 1:
#       break

#     yield num

#     num -= 1


# # ================
# func = generator_func(5)
# print(func, "\n")

# print(*func)
# # print(*func)
# print(list(func), "\n")

# # ყოველ ჯერზე უნდა შევავსოთ გენერარტორი ახალი მონაცემებით,
# # შეიძლება 5-ის ნაცვლად გადავცეთ 50.
# # თუმცა, შესაძლებელია გენერატორი გარდავქმნათ სიად, კორტეჟად, სეტად და
# # აღარ დაგვჭირდება გენერატორის შევსება მონაცემებით.

# func = list(generator_func(5))

# print(func)
# print(*func)
# print(func)






# გენერატორის გამოყენებით დავაგენერიროთ კენტი რიცხვები

# def odd_nums():
#   num = 1

#   while True:
#     yield num

#     num += 2


# # =============
# func = odd_nums()

# # for ციკლის გამოყენების შემთხვევაში მივიღებთ უსასრულო ციკლს
# # for item in func:
# #   print(item)


# # გამოვიყენოთ next() ფუნქცია და მივიღებთ კენტ რიცხვებს რამდენჯერაც გამოვიძახებთ next() ფუნქციას
# print(next(func))
# print(next(func))
# print(next(func))





# odd_nums() ფუნქციაში yield შევცვალოთ return-ით.
# ამ შემთხვევაში ფუნქცია გაჩერდება და დაგვიბრუნებს მხოლოდ ერთ კენტ რიცხვს
# def odd_nums():
#   num = 1

#   while True:
#     return num

#     num += 2


# # =============
# print(odd_nums())
# print(odd_nums())
# print(odd_nums())





# num += 2 ავიტანოთ return num-ის ზემოთ

# def odd_nums():
#   num = 1

#   while True:
#     num += 2

#     return num


# # =============
# print(odd_nums())
# print(odd_nums())
# print(odd_nums())




# გენერატორის გამოსახულება – Generator Expression

# square_list = [x ** 2 for x in range(100)]
# square_gen = (x ** 2 for x in range(100))

# print(square_list, "\n")
# print(square_gen, "\n")

# print(next(square_gen))
# print(next(square_gen))
# print(next(square_gen))




# გენერატოზე გამოვიყენოთ for ციკლი.
# შედეგი იგივეა.

# square_gen = (x ** 2 for x in range(100))

# for item in square_gen:
#   print(item, end=' ')

# print()




# square_list-სა და square_gen-ის განსხვავება

# import sys

# square_list = [x ** 2 for x in range(100)]
# square_gen = (x ** 2 for x in range(100))

# print(sys.getsizeof(square_list))
# print(sys.getsizeof(square_gen), "\n")


# square_list = [x ** 2 for x in range(10 ** 5)]
# square_gen = (x ** 2 for x in range(10 ** 5))

# print(sys.getsizeof(square_list))
# print(sys.getsizeof(square_gen), "\n")




# ჩაშენებული ფუნქციების გამოყენებისას ვიღებთ გენერატორებს
# map(), filter(), zip() ფუნქციები გვიბრუნებენ შესაბამის გენერატორებს

# numbers = [17, 54, 21, 19, 2, 84, 11, 56]
# even_numbers = filter(lambda x: x % 2 == 0, numbers)

# print(even_numbers)
# # print(*even_numbers)
# # print(list(even_numbers))

# print()

# for num in even_numbers:
#   print(num)





# Generator with send()

# def accumulator():
#   total = 0

#   while True:
#     value = yield total

#     if value is None:
#       break

#     total += value


# # ===============
# acc = accumulator()     # გენერატორის შექმნა

# print(next(acc))        # გენერატორის გაშვება და დაპაუზება yield-ზე
# print(acc.send(10))     # გაგრძელდა გენერატორის მუშაობა: value = 10, yield total-ის მაგივრად ჯდება 10
# print(acc.send(20))
# print(acc.send(30))


# # print(acc.send(None))
# # print(acc.send(10))
# # print(acc.send(20))
# # print(acc.send(30))





# yield from


# # ძველი მიდგომა
# def generator_1():
#   yield 'A'
#   yield 'B'


# def generator_2():
#   yield 'C'
#   yield 'D'


# def combined_generator():
#   for item in generator_1():
#     yield item

#   for item in generator_2():
#     yield item


# # ==============
# print(combined_generator())
# print(*combined_generator(), "\n")

# for item in combined_generator():
#   print(item)



# თანამედროვე მიდგომა

# def generator_1():
#   yield 'A'
#   yield 'B'


# def generator_2():
#   yield 'C'
#   yield 'D'


# def generator_3():
#   yield 'E'
#   yield 'F'


# def combined_generator():
#   yield from generator_1()
#   yield from generator_2()
#   yield from generator_3()


# # # ==============
# print(combined_generator())
# print(*combined_generator(), "\n")

# for item in combined_generator():
#   print(item)





# დეკორატორი და გენერატორი ერთად

# from time import time
# from functools import wraps

# def timer(func):
#   @wraps (func)
#   def wrapper(*args, ** kwargs):
#     start = time()

#     result = func(*args, ** kwargs)

#     elapsed = time() - start
    
#     print(f"{func .__name__} Completed in {elapsed:.4f} seconds")
    
#     return result
  
#   return wrapper


# @timer
# def process_large_data():
#   # Generator expression inside - memory efficient
#   return sum(x ** 2 for x in range(1_000_000) if x % 139 == 103)


# # =============
# print(process_large_data())