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





# ფაქტორიალის გამოთვლა რეკურსიული ფუნქციის გამოყენებით

'''
5! = 5 * 4 * 3 * 2 * 1
5! = 5 * 4!
         4! = 4 * 3!
                  3! = 3 * 2!
                           2! = 2 * 1!
                                    1! = 1
fact(n) = n * fact(n - 1)
'''

def factorial(n):
  if n < 2:
    return 1

  return n * factorial(n - 1)


# =================
print(factorial(5))     # print(factorial(abs(5)))



# 5!  ===>  5 * (5-1)!    ...         ===>  5 * 24 = 120
# 4!  ===>  4 * (4-1)!    ...         ===>  4 * 6 = 24
# 3!  ===>  3 * (3-1)!    ...         ===>  3 * 2 = 6
# 2!  ===>  2 * (2-1)!    ...         ===>  2 * 1 = 2
# 1!  ====> 1