# # ცარიელი სია

# empty_lst = []
# print(empty_lst)
# print(type(empty_lst), "\n")

# empty_lst = list()
# print(empty_lst)
# print(type(empty_lst), "\n")



# numbers = [1, 2, 3, 4, 5]
# print(numbers, "\n")

# names = ["John", "Ann", "Bob", "Allice"]
# print(names, "\n")

# mixed_lst = [1, "Python", 3.14, True, 20, False]
# print(mixed_lst, "\n")




# my_list = [1, "str", [5, 8], 2.56, True]

# print(my_list, type(my_list), id(my_list), "\n")

# print(my_list[0], type(my_list[0]), id(my_list[0]))
# print(my_list[1], type(my_list[1]), id(my_list[1]))
# print(my_list[2], type(my_list[2]), id(my_list[2]))
# print(my_list[-1], type(my_list[-1]), id(my_list[-1]), "\n")

# # print(my_list[10])    # IndexError: list index out of range

# print(my_list[2][0], type(my_list[2][0]), id(my_list[2][0]), "\n")





# # ჭრები სიაში – List slicing

# lst = [12, 8, 45, 109, 23, 61, 4, 11, 7, 69, 18]

# print(lst[0:5])
# print(lst[:5])
# print(lst[5:])
# print(lst[3:8])
# print(lst[::2])
# print(lst[::-1])
# print(lst[::-3])
# print(lst[-2:3:-1])




# # სტრიქონები წარმოადგენენ უცლელ მონაცემთა ტიპებს

# name = "Python"
# print(name, id(name)) 

# name = name.lower()
# print(name, id(name)) 



# # რადიკალურად განსხვავებული სიტუაცია გვაქვს სიების შემთხვევაში

# numbers = [15, 21, 14, 87, 16, 2, 37]
# print(numbers, id(numbers))

# numbers.append(10)
# print(numbers, id(numbers), "\n")


# fruits = ['apple', 'cherry', 'orange', 'banana']
# print(fruits, id(fruits))

# fruits[0] = 'kiwi'
# print(fruits, id(fruits))



# # სიის სიგრძე – ელემენტების რაოდენობა – len()

# arr = [100, 2, 3, 4, 9, 11, 50]
# print(len(arr))





# # ელემენტის ჩამატება სიაში. მეთოდები: .append(), .extend(), .insert()

# arr1 = [100, 2, 3, 4, 9, 11, 50]
# print(arr1, "\n")

# arr1.append("200")
# print(arr1, "\n")

# arr1.append([200, 10, "text"])
# print(arr1, "\n")

# arr1.extend([1, 2, 3])
# # arr1 += [1, 2, 3]
# print(arr1, "\n")

# arr1.insert(2, 56)
# print(arr1, "\n")

# arr1.insert(0, "start")
# arr1.insert(-1, True)
# arr1.insert(len(arr1), True)
# print(arr1, "\n")



# # ელემენტის წაშლა სიიდან. მეთოდები: .remove(), .pop(), ოპერატორი del
# # სიის გასუფთავება. მეთოდი .clear()

# # .remove()
# arr1 = ['start', 100, 2, 56, 3, 4, 9, 11, 50, '200', [200, 10, 'text'], 1, 2, True, 3, True] 

# arr1.remove(9)
# print(arr1)

# # წავშალოთ ელემენტი 'text'
# # arr1.remove('text')  # ValueError: list.remove(x): x not in list
# arr1[9].remove('text')
# print(arr1, "\n")


# # რეალურად ასე უნდა ჩავწეროთ
# for i in arr1:
#   if type(i) == list and 'text' in i:
#     i.remove('text')

# print(arr1, "\n")


# # .pop()
# popped_element = arr1.pop()
# print(arr1)
# print(popped_element, "\n")

# arr1.pop(0)
# print(arr1, "\n")


# # del
# del arr1[5]
# print(arr1, "\n")

# del arr1
# # print(arr1)  # NameError: name 'arr1' is not defined


# # .clear()
# arr1 = ['start', 100, 2, 56, 3, 4, 9, 11, 50, '200', [200, 10, 'text'], 1, 2, True, 3, True] 

# arr1.clear()
# print(arr1)




# # სიის სხვადასახვა მეთოდები

# # მეთოდები: .min(), max(), .sum()

# nums = [3, 10, 7, 2, 11, 1, 15, 11]

# print(len(nums))
# print(min(nums))
# print(max(nums))
# print(sum(nums))
# print(sum(nums) / len(nums))




# # მეთოდი .index()

# arr1 = ['start', 100, 2, 56, 3, 4, 11, 50, '200', True, [200, 10, 'text'], 'paata']

# print(arr1.index(11))
# print(arr1.index(True))
# # print(arr1.index(False))  # ValueError: False is not in list

# if False in arr1:
#   print(arr1.index(False))
# else:
#   print("Element not found")



# # მეთოდი .count()

# arr = [1, 2, 3, 4, 4, 5]

# print(arr.count(4))
# print(arr.count(2))
# print(arr.count(0))
# print(arr.count("text"))





# # სიის დუბლირება

# arr1 = ['start', 100, 2, 56, 3, 4, 11, 50, '200', True, [200, 10, 'text'], 'paata']
# arr2 = arr1

# print(arr1, id(arr1))
# print(arr2, id(arr2), "\n")

# arr2.pop()
# print(arr1)
# print(arr2, "\n\n")


# arr2 = arr1.copy()   # arr2 = arr1[:]
# print(arr1, id(arr1))
# print(arr2, id(arr2), "\n")

# arr2.pop()

# print(arr1)
# print(arr2)




# # სიის შებრუნება. მეთოდები .reverse(), reversed()

# arr = [1, 2, 3, 4, 4, 5]

# arr.reverse()
# print(arr, "\n")


# arr = [1, 2, 3, 4, 4, 5]
# print(reversed(arr))
# print(*reversed(arr))
# print(list(reversed(arr)), "\n")

# print(arr, "\n")

# arr = list(reversed(arr))
# print(arr, "\n")


# arr1 = [1, 2, 3, 4, 4, 5]
# arr2 = arr1[::-1]

# print(arr1)
# print(arr2)





# # სიის სორტირება. მეთოდები: .sort(), sorted()

# arr = [17, 12, 21, 8, 13, 4, 11, 16]
# print(arr, "\n")

# arr.sort()
# print(arr)

# arr.sort(reverse=True)
# print(arr, "\n\n")


# arr = [17, 12, 21, 8, 13, 4, 11, 16]
# print(arr, "\n")

# print(sorted(arr))
# print(sorted(arr, reverse=True), "\n")

# sorted_arr = sorted(arr)
# print(sorted_arr)

# sorted_arr = sorted(arr, reverse=True)
# print(sorted_arr)




# # სიის სორტირება. მეთოდები: .sort(), sorted()  არგუმენტი key

# # ==========> .sort() <==========
# arr = [17, 40, 12, 21, 8, 13, 4, 11, 16, 31]

# print("\n  Method .sort()")
# print("=" * 42)

# arr.sort()
# print(" ", arr)


# # რიცხვები დავალაგოთ ციფრთა ჯამის მიხედვით ზრდადობით, კლებადობით
# # arr.sort(key=lambda x: sum(int(y) for y in str(x)))
# arr.sort(key=lambda x: (sum(int(y) for y in str(x)), x))  # ყველა ვარიანტში სწორია
# print(" ", arr)

# arr.sort(key=lambda x: (sum(int(y) for y in str(x)), x), reverse=True)
# print(" ", arr, "\n\n")


# # ==========> sorted() <==========
# arr = [17, 40, 12, 21, 8, 13, 4, 11, 16, 31]

# print("  Function sorted()")
# print("=" * 42)

# sorted_arr = sorted(arr)
# print(" ", sorted_arr)

# sorted_arr = sorted(arr, key=lambda x: (sum(int(y) for y in str(x)), x))
# print(" ", sorted_arr)

# sorted_arr = sorted(arr, key=lambda x: (sum(int(y) for y in str(x)), x), reverse=True)
# print(" ", sorted_arr, "\n\n")



# # არგუმენტი key

# # ==========> .sort() <==========
# names = ['John', 'Jack', 'Lora', 'Michael', 'Jenifer', 'Mike', 'Lee', 'ann', 'Andrew', 'Barby']

# print("\n  Method .sort()")
# print("=" * 91)

# names.sort()
# print(" ", names)

# names.sort(key=lambda name: name.lower())
# print(" ", names)

# names.sort(key=lambda name: (len(name), name.lower()))
# print(" ", names)

# names.sort(key=lambda name: (len(name), name.lower()), reverse=True)
# print(" ", names, "\n\n")


# # ==========> sorted() <==========
# names = ['John', 'Jack', 'Lora', 'Michael', 'Jenifer', 'Mike', 'Lee', 'ann', 'Andrew', 'Barby']

# print("  Function sorted()")
# print("=" * 91)

# sorted_names = sorted(names)
# print(" ", sorted_names)

# sorted_names = sorted(names, key=lambda name: name.lower())
# print(" ", sorted_names)

# sorted_names = sorted(names, key=lambda name: (len(name), name.lower()))
# print(" ", sorted_names)

# sorted_names = sorted(names, key=lambda name: (len(name), name.lower()), reverse=True)
# print(" ", sorted_names, "\n\n")





# # მეთოდი copy.deepcopy()

# arr1 = ['start', 100, 2, 56, 3, 4, 11, 50, '200', True, [200, 10, 'text'], 'paata']

# arr2 = arr1.copy()    # arr2 = arr1[:]

# # arr2[10] = 0
# del arr2[10][-1]

# print(arr1)
# print(arr2)


# # ასეთი რამ რომ არ მოხდეს სააჭორია deepcopy() ფუნქციის გამოყენება

# # import copy
# from copy import deepcopy

# arr1 = ['start', 100, 2, 56, 3, 4, 11, 50, '200', True, [200, 10, 'text'], 'paata']

# arr2 = deepcopy(arr1)    # arr2 = arr1[:]

# # arr2[10] = 0
# del arr2[10][-1]

# print(arr1)
# print(arr2)




# სიის ჩართულობა – List Comprehension

# nums = []

# for i in range(1, 11):
#   nums.append(i)

#   # print(nums)

# print(nums)


# nums = [i for i in range(1, 10)]
# print(nums, "\n")

# squares = [i ** 2 for i in range(1, 10)]
# print(squares, "\n")

# evens = [i for i in range(1, 10) if i % 2 == 0]
# print(evens, "\n")

# odds = [i for i in range(1, 10) if i % 2 == 1]
# print(odds)