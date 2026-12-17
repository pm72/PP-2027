# წინა ლექციის მასალის გამეორება

# იტერატორი

# nums = [17, 54, 21, 2, 65, 14, 28]
# # iter_nums = iter(nums)

# # print(next(iter_nums))
# # print(next(iter_nums))

# # print(iter_nums)
# # print(*iter_nums)
# # print(*iter_nums)
# # print(list(iter_nums), "\n")

# # print(next(iter_nums))

# for item in nums:
#   print(item)






# გენერატორი

# def countdown(n):
#   print("Starting countdown ... ")

#   while n > 0:
#     yield n # Pause here, return n

#     n -= 1
    
#     yield ''


# # =====================
# func = countdown(5)

# next(func)              # print("Starting countdown ...")   n = 5

# print(next(func))       # n = 4    print('')
# print(next(func))       # print(4)
# print(next(func))       # n = 3   print('')






# def countdown(n):
#   print("Starting countdown ... ")

#   while n > 0:
#     yield n # Pause here, return n

#     n -= 1
    
#     yield ''


# # =====================
# func = countdown(5)

# print(*func, "\n")

# for item in func:
#   print(item)

# print(list(func))






# def countdown(n):
#   print("Starting countdown ... ")

#   while n > 0:
#     yield n # Pause here, return n

#     n -= 1
    
#     yield ''


# # =====================
# print(*countdown(5), "\n")

# for item in countdown(5):
#   print(item)






# # სულ სხვა შემთხვევა გვაქვს `while` ციკლთან მიმართერბაში. აქ იტერატორი და next() ფუნქცია არ გვაქვს.
# # სამაგიეროდ გვაქვს ინდექსები და კოლექციის ელემენტებს ვწვდებით შესაბამისი ინდექსით.

# nums = [17, 54, 21, 2, 65, 14, 28]

# i = 0

# while i < len(nums):
#   print(nums[i])

#   i += 1





# .send()

# def accumulator():
#   total = 0

#   while True:
#     value = yield total
    
#     if value is not None:
#       total += value


# # ===========
# acc = accumulator()

# next(acc)

# print(acc.send(10))
# print(acc.send(5))





# yield from

# from typing import Any

# def flatten(a: list):
#   for item in a:
#     # if isinstance (item, (list, set, dict)):
#     # if type(item) == list or type(item) == set or type(item) == dict:
#     # if any((type(item) == list, type(item) == set, type(item) == dict)):
#     if type(item) in (list, set, dict):
#       yield from flatten(item)
#     else:
#       yield item


# # ====================
# arr = [1, 2, "hello", [56, 21, {22, 78}, [1.56], 78], 0, .26, [True, 0, False, 1, {'title': 'The wolf'}]]

# print(*flatten(arr))





# თუ ლექსიკონის მნიშვნელობა dict_values()`გვინდა, მაშინ მოვიქცეთ ასე:

# def flatten(a: list):
#   for item in a:
#     if type(item) in (list, set):
#       yield from flatten(item)
#     else:
#       yield item


# # ====================
# arr = [1, 2, "hello", [56, 21, {22, 78}, [1.56], 78], 0, .26, [True, 0, False, 1, {'title': 'The wolf'}]]

# arr = list(flatten(arr))
# print(arr, "\n")

# for item in arr:
#   if type(item) == dict:
#     i = arr.index(item)
#     del arr[i]

#     arr.insert(i, *item.values())       # items.valeus() = dict_values(['The wolf'])

# print(arr)




# Generator Expressions

import sys

squares_list = [x ** 2 for x in range(1_000)]
squares_gen = (x ** 2 for x in range(1_000))

print(sys.getsizeof(squares_list), "bytes")
print(sys.getsizeof(squares_gen), "bytes")