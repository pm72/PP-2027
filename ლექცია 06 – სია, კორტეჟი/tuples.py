# კორტეჟი – tuple

# # შევქმნათ ცარიელი კორტეჟი

# empty_tuple = ()
# print(empty_tuple)




# # ახლა, კორტეჟში მონაცემები მოვათავსოთ...

# test_tuple = (1, "Hello", .5)

# print(test_tuple)
# print(test_tuple[1])
# print(test_tuple[2])




# # როგორც ვიცით, სიის ელემენტის შეცვლა შეგვიძლია...

# arr = [1, "Hello", .5]
# arr[1] = 'Hi'

# print(arr)




# # მაგრამ კორტეჟის შემთხვევაში ეს დაუშვებელია.

# test_tuple = (1, "Hello", .5)
# test_tuple[1] = 'Hi'    # TypeError: 'tuple' object does not support item assignment




# test_tuple = (1, "Hello", .5)

# print(test_tuple.count(1))
# print(len(test_tuple.))



# users = ('admin',)
# print(users)

# users = list(users)

# users.append('linda55')
# users.append('paola89')
# users.append('sulamita')

# users = tuple(users)

# print(users)




# test_tuple = (1, "Hello", .5, [1, 2, 3, 4])
# print(test_tuple[-1], id(test_tuple))

# # test_tuple[-1] = 10   # TypeError: 'tuple' object does not support item assignment
# test_tuple[-1][1] = 10

# print(test_tuple, id(test_tuple))


# fruits_tuple = ('apple', 'Orange', 'banana', 'chery')

# for fruit in fruits_tuple:
#   print(fruit.title())

# print()

# fruits_list = ['apple', 'Orange', 'banana', 'chery']

# for fruit in fruits_list:
#   print(fruit.title())


# განფუთვა – unpacking

# student = ("giorgi", 20, "Tbilisi")
# name, age, city = student

# print("name:", name)
# print("age:", age)
# print("city:", city)



# students = (
#   ('Giorgi', 20, 'Tbilisi'),
#   ('Linda', 23, 'Batumi'),
#   ('Kato', 19, 'Kutaisi'),
#   ('Kote', 22, 'Telavi'),
# )

# for student in students:
#   print(student)

# print()

# for name, age, city in students:
#   print(name)
#   print(age)
#   print(city, "\n")





#### კორტეჟის ჩართულობა – tuple comprehension

# args = range(4, 59, 3)

# nums = tuple(i for i in args if i % 2)
# print(nums)

# nums = tuple(i for i in args if i % 3 == 0)
# print(nums)

# nums = tuple(i for i in args if i % 3 == 1)
# print(nums)

# nums = tuple(i for i in args if i % 3 == 2)
# print(nums)




cells = tuple((row, col) for row in range(1, 8) for col in range(1, 7))

# print(cells, "\n")

for i, cell in enumerate(cells, 1):
  if i % 6:
    print(cell, end='\t')
  else:
    print(cell)
    