# # frozenset

# frozen = frozenset([1, 2, 3, 4, 3, 5, 4, 2, 6, 1])
# print(frozen)

# frozen.




# count = 0

# for _ in "Python":
#   count += 1

# print(count)

# # პითონში ჩაშენებული len() ფუნქციის გამოყენებით უფრო მარტივად გამოვთვლით სტრიქონის სიგრძეს
# print(len("Python"))





# # შემოტანილი, დაიმპორტებული ფუნქციები
# import time   # მოდული – პითონის ფაილი time.py

# print(time.time())
# print(time.ctime())




# # ფუნქციის შექმნა
# def calculate_sum():
#   print(5 + 3)



# # =======================
# # ფუნქციის გამოძახება
# calculate_sum()




# def calculate_sum():
#   x = 51
#   y = 38

#   print(x + y)



# # =======================

# calculate_sum()
# calculate_sum()
# calculate_sum()

# print("Hello")

# calculate_sum()




# პარამეტრები და არგუმენტები
# def calculate_sum(x):     # x -- პარამეტრე
#   print(x)



# # ====================
# calculate_sum(5)        # 5 -- არგუმენტი
# calculate_sum(12)       # 12 -- არგუმენტი





# def calculate_sum(x, y):
#   print(f"{x} + {y} = {x + y}")



# # ====================
# calculate_sum(5, 3)
# calculate_sum(12, 57)




# def full_name(first_name, last_name):
#   print(f"Hello {first_name} {last_name}!")



# # ==============================
# full_name("John", "Doe")



# დასახელებული არგუმენტები -- keyword arguments
# def full_name(first_name, last_name):
#   print(f"Hello {first_name} {last_name}!")



# # ==============================
# full_name(last_name="Goe", first_name="John")






### ნაგულისხმევი პარამეტრები – default parameters
# def full_name(first_name, last_name, status='student'):
#   print(f"\nHello {first_name} {last_name}! Status: {status.title()}.")



# # ==================
# f_name = input("Enter your first name: ").title()
# l_name = input("Enter your last name: ").title()

# full_name(f_name, l_name)

# full_name("Dodo", "Lazishvili", "Teacher")
# full_name(last_name="Mamporia", status='Lecturer', first_name='Paata')






# მოდით, ფუნქციას დავუმატოთ ერთი პარამეტრი `age`.
# def full_name(first_name, last_name, age, status='student'):
#   print(f"\nHello {first_name} {last_name}! You are {age}. Status: {status.title()}.")



# # ======================
# f_name = input("Enter your first name: ").title()
# l_name = input("Enter your last name: ").title()

# full_name(f_name, l_name, "teacher")   # 'teacher' არგუმენტი რომელ პარამეტრს გადაეცემა?





# # ფუნქციას სწორად გადავცეთ არგუმენტები...
# def full_name(first_name, last_name, age, status='student'):
#   print(f"\nHello {first_name} {last_name}! You are {age}. Status: {status.title()}.")



# # ======================
# f_name = input("Enter your first name: ").title()
# l_name = input("Enter your last name: ").title()

# # full_name(f_name, l_name, status="teacher")   # TypeError: full_name() missing 1 required positional argument: 'age'
# full_name(f_name, l_name, 38, status="teacher")
# full_name(f_name, l_name, status="teacher", age=42)







# # ნაგულისხმევი reference პარამეტრები
# def appent_item(item, lst=[]):
#   lst.append(item)

#   print(lst)


# def dict_item(key, item, items={}):
#   items[key] = item

#   print(items)


# def set_item(item, unique_items=set()):
#   unique_items.add(item)

#   print(unique_items)


# def str_item(item, text=''):    # non-reference
#   text += item

#   print(text)


# # განსახილველად არასავალდებულო 
# # def str_item(*items, text=''):    # non-reference
# #   for item in items:
# #     text += item + ' '
  
# #   print(text)



# # ==================
# appent_item("Python")
# appent_item("Java")

# print()

# dict_item('course', 'Programming')
# dict_item('language', 'Python')

# print()

# set_item("Python")
# set_item("Java")

# print()

# str_item("Python")
# str_item("Java")

# # str_item("Python", 'Java')






# # სწორი ვარიანტი
# def appent_item(item, lst=None):
#   if lst is None:   # if not lst
#     lst = []
  
#   lst.append(item)

#   print(lst)



# # =====================
# appent_item('Python')
# appent_item('Java')
# appent_item('C++')
# # appent_item('C#', 'PHP')    # AttributeError: 'str' object has no attribute 'append'

# appent_item('Python', ['Java', 'C++', 'C#', 'PHP', 'JavaScript'])







# # ოპერატორი return
# def appent_item(item, lst=None):
#   if lst is None:   # if not lst
#     lst = []
  
#   lst.append(item)

#   print(lst)



# # =====================
# print(appent_item("Python"))






# def full_name(first_name, last_name):
#   return f"{first_name} {last_name}"



# # ================
# f_name = input("Enter your first name: ").title()
# l_name = input("Enter your last name: ").title()

# # full_name(f_name, l_name)

# print(f"\n{full_name(f_name, l_name)}")

# name = full_name(f_name, l_name)
# print(name)






# def full_name(first_name, last_name):
#   return f"{first_name} {last_name}"


# def greeting(full_name):
#   return f"Hello {full_name}!"



# # ===================
# f_name = input("Enter your first name: ").title()
# l_name = input("Enter your last name: ").title()

# name = full_name(f_name, l_name)

# print(f"\n{greeting(name)}")
# print(f"{greeting(full_name(f_name, l_name))}")





# # ოპერატორი return წყვეტს ფუნქციის მუშაობას
# def check_age(age):
#   if age < 0:
#     return "Invalid age"

#   print("Validating positive age...")

#   if age < 18:
#     return "You are younger then 18"
#   else:
#     return "You are older then 18"

#   print("After validation...")    # Hint: Code is structurally unreachable



# # ==================
# print(check_age(-10), "\n")

# print(check_age(15), "\n")
# print(check_age(21), "\n")






# # ფუნქციას შეუძლია ერთზე მეტი მნიშვნელობის დაბრუნება
# def divmod(a, b):
#   return a // b, a % b



# # =======================
# print(divmod(10, 3), "\n")

# # კორტეჟის განფუთვა
# floor_division, modulus = divmod(10, 3)

# print("Floor division =", floor_division)
# print("Modulus =", modulus)







# # ლოკალური და გლობალური ცვლადები
# def sum2():
#   x = 5     # ლოკალური ცვლადი
#   y = 3     # ლოკალური ცვლადი

#   return x + y



# # ====================
# # print(x)    # NameError: name 'x' is not defined

# x = 10      # გლობალური ცვლადი

# print(x)





# # *args პარამეტრი
# def student(name, age, *args):
#   return f"{name} is {age} years old. {args}"



# # ====================
# print(student("John", 20, "Tbilisi", "Reading", "Programming", 2001), "\n")

# # args ერგუმენტები უფრო გასაგებად ჩავწერროთ
# print(student("John", 20, "citi -- Tbilisi", "Hobby -- Reading", "Learning -- Programming", 2001))






# # **kwargs პარამეტრი
# def student(name, age, *args, **kwargs):
#   return f"{name} is {age} years old. {args}, {kwargs}"



# # =================
# print(student("John", 20, "Reading", "Programming", city="Tbilisi", subject="Python", scores=[89, 67, 100, 87, 96]))






# დოკუმენტ სტრიქონი -- docstring

# მივიტანოთ „მაუსი“ random-თან ან randint-თან და დავაწკაპუნოთ დავინახავთ შესაბამის კოდს სადაც აღწერილია ფუნქციონალი 
# from random import randint

def calculate_sum():
  """
  ## This function adds two numbers and prints the result.
  ### 5 + 3 = 8
  """


  print(5 + 3)



# ==================
calculate_sum()