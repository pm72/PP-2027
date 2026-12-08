# # *args
# def calculate_sum1(*args):
#   total = 0

#   for num in args:
#     total += num

#   return total


# def calculate_sum2(*args):
#   return sum(args)


# # შერეული *args არგუმენტები
# def calculate_sum3(*args):
#   total = 0

#   for i in args:
#     if type(i) in (int, float):
#       total += i

#   return total



# # =====================
# print(calculate_sum1(2, 6))
# print(calculate_sum1(2, 6, 10, 20, 15), "\n")

# print(calculate_sum2(2, 6))
# print(calculate_sum2(2, 6, 10, 20, 15), "\n")

# print(calculate_sum3(15, 2.15, True, 20, 1.59, "Hello", [10, 80, False], 2.12))




# # **kwargs
# def student_info(**kwargs):
#   return kwargs


# # ==================
# print(student_info(name="John", age=20, city='Tbilisi'))








# # პოზიციური, `*args` და `**kwargs` პარამეტრები
# def example(a, b, *args, **kwargs):
#   print("Normal:", a, b)
#   print("Args:", args)
#   print("Kwargs:", kwargs)



# # =================
# example(1, 2, 3, 4, x=10, y=20)






# # განფუთვა * და ** – Unpacking with * and **
# def add1(a, b, c):
#   return a + b + c


# def add2(*args):
#   return sum(args)


# def user_info1(name, age):
#   return f"{name} is {age}."


# def user_info2(**kwargs):
#   if 'name' in kwargs and 'subject' in kwargs and 'scores' in kwargs:
#     message = f"""
# Students info:
#   Name: {kwargs['name']}
#   Subject {kwargs['subject']}
#   Scores: {kwargs['scores']}
# """

#     return message



# # =================
# nums1 = [10, 20, 30]
# nums2 = (1.56, 0.36, 2.89, 1.01, 0.34)

# print(add1(*nums1))
# print(add2(*nums2), "\n")

# data1 = {'name': "Dato", 'age': 35}
# data2 = {'name': "Alex", 'subject': 'Java', 'scores': [89, 86, 96, 88]}

# print(user_info1(**data1))
# print(user_info2(**data2))





### რეკურსია

# უსასრულო რეკურსია

# def recursive(value):
#   print(value)
  
#   recursive(value + 1)


# # ==================
# recursive(1)

# # RecursionError: maximum recursion depth exceeded





# def recursive(value):
#   print(value)                  # 1               2               3               4

#   if value < 4:                 # True            True            True            False
#     recursive(value + 1)        # recirsive(1+1)  recirsive(2+1)  recirsive(3+1)
#                                 # ...             ...             ...             None
#                                 # ...             ...             None
#                                 # ...             None
#                                 # None


# # ==================
# recursive(1)







# def recursive(value):
#   print(value)                  # 1               2               3               4

#   if value < 4:                 # True            True            True            False
#     recursive(value + 1)        # recirsive(1+1)  recirsive(2+1)  recirsive(3+1)
#                                 # ...             ...             ...             
#   print(value)                  # ...             ...             ...             4
#                                 # ...             ...             ...             None
#                                 # ...             ...             3
#                                 # ...             ...             None
#                                 # ...             2
#                                 # ...             None
#                                 # 1
#                                 # None


# # ==================
# recursive(1)





# # print(value) შევწიოთ if-ში. რას დაბეჭდავს?

# def recursive(value):
#   print(value)              # 1               2               3               4
  
#   if value < 4:             # True            True            Yrue            False
#     recursive(value + 1)    # recursive(1+1)  recursive(2+1)  recursive(3+1)
#                             # ...             ...             ...             None
#     print(value)            # ...             ...             3
#                             # ...             ...             None
#                             # ...             2
#                             # ...             None
#                             # 1
#                             # None  


# # ==================
# recursive(1)



# 1
# 2
# 3
# 4
# 3
# 2
# 1





# ფაქტორიალის გამოთვლა ციკლით

# def factorial(number: int):
#   result = 1
  
#   for i in range(2, number + 1):
#     result *= i
  
#   return result


# # ====================
# num = 5

# print(f"{num}! = {factorial(num)}")





# # ფაქტორიალის გამოთვლა რეკურსიული ფუნქციის გამოყენებით

# '''
# 5! = 5 * 4 * 3 * 2 * 1
# 5! = 5 * 4!
#          4! = 4 * 3!
#                   3! = 3 * 2!
#                            2! = 2 * 1!
#                                     1! = 1
# fact(n) = n * fact(n - 1)
# '''

# def factorial(n):
#   if n < 2:
#     return 1

#   return n * factorial(n - 1)


# # =================
# print(factorial(5))     # print(factorial(abs(5)))



# # 5!  ===>  5 * (5-1)!    ...         ===>  5 * 24 = 120
# # 4!  ===>  4 * (4-1)!    ...         ===>  4 * 6 = 24
# # 3!  ===>  3 * (3-1)!    ...         ===>  3 * 2 = 6
# # 2!  ===>  2 * (2-1)!    ...         ===>  2 * 1 = 2
# # 1!  ====> 1





# ფიბონაჩის რიცხვები ციკლის გამოყენებით

# 0 1 1 2 3 5 8 13 21 34 55 89 ...

# ფიბონაჩის მიმდევრობა მითითებულ რიცხვამდე

# def fibo(n):               # 10
#   a, b = 0, 1              # 0 1

#   while a < n:             # 0 < 10   1 < 10    1 < 10    2 < 10    3 < 10    5 < 10    8 < 10    13 < 10
#     print(a, end=' ')      # 0        1         1         2         3         5         8

#     a, b = b, a + b        # 1 1      1 2       2 3       3 5       5 8       8 13      13  21

#   print()



# # ==============
# fibo(10)






# # ფიბონაჩის N მიმდევრობა ფუნქციაში გადაცემული პარამეტრის მიხედვით

# # 0 1 1 2 3 5 8 13 21 34 55 89 ...

# def fibo(n):
#   a, b = 0, 1

#   for _ in range(n + 1):
#     print(a, end=' ')

#     a, b = b, a + b

#   print()



# # ==============
# fibo(10)





# # ფიბონაჩის რიცხვები რეკურსიული ფუნქციით

# def fibo(n):
#   if n in (0, 1):
#     return n

#   return fibo(n - 1) + fibo(n - 2)



# # ===============
# n = 10
# res = fibo(n)

# print(res, "\n")

# for i in range(n + 1):
#   print(fibo(i), end=' ')




# def fibo(n, f=[0, 1]):
#   if n < 2 or len(f) == n:
#     return f

#   f.append(f[-1] + f[-2])

#   return fibo(n, f)



# # ===================
# num = 10

# res = fibo(num + 1)

# print(*res)
# print(res[-1])






# lambda – ანონიმური ფუნქცია

# განვიხილოთ მარტივი სტანდარტული ფუნქცია

# def square(x):
#   return x ** 2



# # ===============
# print(square)
# print(square(5))





# იგივე გავაკეთოთ lambda ფუნქციით

# res = lambda x: x ** 2

# print(res)
# print(res(5), "\n")

# print(lambda x: x ** 2)
# print((lambda x: x ** 2)(5))





# lambda ფუნქციის მაგალითები

# res = lambda x, y: x + y

# # print(res())          # TypeError: <lambda>() missing 2 required positional arguments: 'x' and 'y'
# print(res(15, 37))
# print(res(1.56, 0.23))
# print(res("Hello ", "world"), "\n")
# # print(res(3))         # TypeError: <lambda>() missing 1 required positional argument: 'y'


# max_value = lambda x, y: x if x > y else y

# print(max_value(15, 8))
# print(max_value(1.89, 2.31))
# print(max_value("abc", "abd"))
# print(max_value("bac", "abd"))
# print(max_value("abc", "ad"), "\n")


# max_value = lambda x=5.23, y=1.89: x if x > y else y\

# print(max_value())
# print(max_value(21.36))
# print(max_value(y=2.36))
# print(max_value(42, 41.56))




# შეგვიძლია lambda ფუნქციას დავაბრუნებინოთ f-სტრიქონი if..else-ის გამოყენებით.

# func1 = lambda num: f"Number: {num + 100 if num < 100 else num - 100}"

# print(func1(150))
# print(func1(35))






# lambda ფუნქცია სიაში ჩადგმული ლექსიკონის, კორტეჟის სორტირებისას

# ჩვეულებრივი სიის სორტირება
# lst = [1, 8, 17, 81, 24, 56, 15, 20, 11]

# sorted_lst = sorted(lst)
# print(sorted_lst)

# sorted_lst = sorted(lst, reverse=True)
# print(sorted_lst, "\n")


# სიაში ჩადგმული კორტეჟი

# students = [
#   ("John", 85),
#   ("Ann", 90),
#   ("Bob", 75),
#   ("Alice", 92),
#   ("Tom", 69),
#   ("Tim", 98),
#   ("jimi", 81),
#   ("andrew", 73),
# ]

# sorted_students_by_score = sorted(students, key=lambda st: st[1])
# sorted_students_by_name = sorted(students, key=lambda st: st[0].title())

# print("\nSort by score")
# print("=" * 20)

# for student in sorted_students_by_score:
#   print(student)

# print("\n\nSort by name")
# print("=" * 20)

# for student in sorted_students_by_name:
#   print(student)




# შეიძლება ტრადიციული ფუნქციის გამოყენებაც

# students = [
#   ("John", 85),
#   ("Ann", 90),
#   ("Bob", 75),
#   ("Alice", 92),
#   ("Tom", 69),
#   ("Tim", 98),
#   ("jimi", 81),
#   ("andrew", 73),
# ]

# def sort_students(student):
#   return student[1]
#   # return student[0].title()



# # =======================
# # result = sorted(students, key=sort_students)
# result = sorted(students, key=sort_students, reverse=True)

# for student in result:
#   print(student)





# სორტირება ორი პარამეტრით: ასაკით, ქულით

# students = [
#   ("John", 20, 85),
#   ("Ann", 19, 90),
#   ("Bob", 21, 75),
#   ("Alice", 22, 92),
#   ("Tom", 21, 69),
#   ("Tim", 19, 98),
#   ("jimi", 23, 81),
#   ("andrew", 21, 73),
# ]

# # result = sorted(students, key=lambda st: (st[1], st[2]))
# # result = sorted(students, key=lambda st: (st[1], st[2]), reverse=True)
# result = sorted(students, key=lambda st: (-st[1], st[2]))

# for student in result:
#   print(student)





# სიაში ჩადგმული კორტეჟის მაგივრად გამოვიყენოთ ლექსიკონი
# ავტომობილები დავალაგოთ წლის, ბრენდისა და მოდელის მიხედვით

# cars = [
#   {"brand": "Ford", "year": 2005, 'model': 'Fujen'},
#   {"brand": "BMW", "year": 2015, 'model': 'Bmw6'},
#   {"brand": "Mazda", "year": 2005, 'model': 'Verisa'},
#   {"brand": "Toyota", "year": 2011, 'model': 'Camry'},
#   {"brand": "Toyota", "year": 2007, 'model': 'Corola'},
#   {"brand": "Mazda", "year": 2005, 'model': 'Mazda 6'},
#   {"brand": "Audi", "year": 2005, 'model': 'Q7'},
#   {"brand": "Mercedec", "year": 2015, 'model': 'SL7'},
# ]

# # sorted_cars = sorted(cars, key=lambda car: car['year'])
# # sorted_cars = sorted(cars, key=lambda car: (car['year'], car['brand']))
# # sorted_cars = sorted(cars, key=lambda car: (car['year'], car['brand'], car['model']))
# sorted_cars = sorted(cars, key=lambda car: (-car['year'], car['brand'], car['model']))

# for car in sorted_cars:
#   print(f"{car['year']:<8}{car['brand']:<12}{car['model']}")




# ფუნქცია map

# nums = list(range(1, 11))   # nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# mapped_nums = map(lambda x: x * 2, nums)

# print(mapped_nums)
# print(*mapped_nums)
# print(list(mapped_nums), "\n")

# mapped_nums = list(map(lambda x: x * 2, nums))
# print("Mapped nums:", mapped_nums)

# mapped_evens = list(map(lambda x: x * 2 if x % 2 == 0 else x, nums))
# mapped_odds = list(map(lambda x: x ** 2 if x % 2 else x, nums))

# print("Mapped evens:", mapped_evens)
# print("Mapped odds:", mapped_odds)





# # map() ფუნქცია კარგად მუშაობს რიცხვების ერთ ნაკადას შეტანისას: 15 26 12 89 32

# a, b, c = map(eval, input("Enter three numbers separated by spaces: ").split())
# print(a + b + c, "\n")

# nums = map(eval, input("Enter numbers separated by spaces: ").split())
# print(sum(nums))





# # filter() ფუნქცია გვეხმარება მონაცემების გაფილტვრაში...

# nums = [14, 25, 23, 56, 89, 21, 47, 11, 19, 20, 8, 71]
# filter_nums = list(filter(lambda x: x % 2 == 0, nums))

# print(filter_nums)

# # filter() ფუნქციის გამოყენება უფრო სწრაფია ვიდრე სტანდარტული ციკლი ან სიის ჩართულობა (list comprehension)


# # list comprehension
# evens = [i for i in nums if i % 2 == 0]

# print(evens, "\n")


# e_mails = (
#   'ana89@gmail.com',
#   'linda55@gmail.com',
#   'sulamita@yahoo.com',
#   'agent007@hotmail.com',
#   'henry@gmail.com',
#   'kiomania@yahoo.com'
# )

# filter_emails = list(filter(lambda x: x.endswith('gmail.com'), e_mails))

# print(filter_emails)






# # map() და filter() ფუნქციები lambda-ს გარეშე

# def odd_nums(num):
#   return num % 2



# # ====================
# nums = (12, 58, 71, 92, 59, 61, 28, 13, 87)
# filter_nums = tuple(filter(odd_nums, nums))

# print(filter_nums)






# # ფუნქცია reduce()

# from functools import reduce

# arr = [59, 47, 89, 21, 18, 36, 17]
# sum_of_nums = reduce(lambda x, y: x + y, arr)

# print(sum_of_nums)

# arr = [1.6, 2.3, 0.5, 4.8]
# mul_of_nums = reduce(lambda x, y: x * y, arr)

# print(round(mul_of_nums, 2))





# ფუნქცია zip()

names = ('Lasha', 'Elene', 'Linda', 'Alex', "Demetre", 'Irma')
# scores = (89, 67, 81, 98, 100, 56)
scores = (89, 67, 81, 98, 100, 56, 98, 87, 83)

students_info = tuple(zip(names, scores))

print(students_info, "\n")


names = ('Lasha', 'Elene', 'Linda', 'Alex', "Demetre", 'Irma')
scores = (89, 67, 81, 98, 100, 56)
cities = ('Tbilisi', 'Poti', 'Kutaisi', 'Tbilisi', 'Tbilisi', 'Telavi')

students_info = tuple(zip(names, scores, cities))

print(students_info, "\n")