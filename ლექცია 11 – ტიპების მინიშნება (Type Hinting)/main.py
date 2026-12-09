# ტიპების მინიშნება – Type Hint

# age ცვლადს დავუწეროთ წერტილი და დავინახავთ შესაბამის მეთოდებს, კლასებს, ...
# age.

# age: int = 25
# print(type(age))

# age: int = "Hello"
# print(type(age))

# # age.    # int ტიპის მეთოდებს აჩვენებს

# # age = "Hello"
# # age.    # აქ სტრიქონის მეთოდებს დავინახავთ


# name: str = "Mamuka"
# # name.     # str მეთოდები ჩანს

# name: str = 25    # ასე არ უნდა დავწეროთ
# # name.       # str მეთოდები ჩანს







# მინიშნებები კარგად ჩანს ფუნქციაში აღწერილი პარამეტრების გამოყენებისას.
# ასეთი მიდგომა ხშირად გამოიყენება.

# def full_name(first_name: str, last_name: str):
#   return first_name.capitalize() + ' ' + last_name.capitalize()



# # ===================
# f_name = full_name("John", "Doe")
# print(f_name)



# def full_name(first_name: str, last_name: str):
#   return first_name + last_name



# # ===================
# f_name = full_name(10, 20)
# print(f_name)





# def full_name(first_name, last_name):
#   return first_name. + last_name



# # ===================
# f_name = full_name(10, 20)
# print(f_name)





# ფუნქციის დასაბრუნებელი მნიშვნელობის მინიშნებაც შეგვიძლია მივუთითოთ.

# def full_name(first_name: str, last_name: str) -> str:
#   return first_name.capitalize() + ' ' + last_name.capitalize()



# # ===================
# f_name = full_name('Teona', 'Todua')
# print(f_name)





# ახლა განვიხილო კოლექციები...

# სია

# scores: list = ["Hello", 17, 24, 2.89]
# print(type(scores), "\n")

# # შეცდომა არ აღივრება, თუმცა ასეთი ჩანაწერი არ არის მიღებული 
# scores: list[int] = ["Hello", 17, 24, 2.89]

# # ასეთი მიდგომა ჯობია
# scores: list[int] = [17, 24, 54, 9]
# print(scores)
# print(type(scores), "\n")




# # ლექსიკონი

# student: dict = {
#   'name': 'John',
#   'age': 20
# }

# print(student)
# print(type(student), "\n")



# # ----------------
# # key - გასაგებია რომ 99% სტრიქონია
# # value – პრობლემაა, რადგან ტიპი არაერთგვაროვანია
# # ცოტა ხანბში მივხედავთ საკითხს

# student: dict[str, str] = {
#   'name': 'John',
#   'age': '20'
# }

# print(student)
# print(type(student), "\n")





# # კორტეჟი

# nums = (17, 12, 31, 46)
# print(nums)
# print(type(nums), "\n")


# # ------------------
# nums: tuple[int, int, int, int] = (17, 12, 31, 46)
# print(nums)
# print(type(nums))

# # შეცდომა არც ამ შემთხვევაში აღიძვრება nums: tuple[int] = (17, 12, 31, 46)






# # არასავალდებულო (Optional) და None

# name: str | None = None
# age: int | None = 15

# print(name)
# print(type(name), "\n")

# print(age)
# print(type(age))






# # NoneType ობიექტებთან უსაფრთხო მიდგომა – Safe Handling of None

# def find_first_even(numbers: list[int]) -> int | None:
#   for n in numbers:
#     if n % 2 == 0:
#       return n

#   return None

#   # return next((n for n in numbers if n % 2 == 0), None)



# # =================
# result = find_first_even([29, 37, 3, 89])

# # print(result)

# print("No even number found" if result is None else f"First even: {result}")





# # Any

# from typing import Any

# first_name: Any = 'Givi'
# first_name: Any = []

# print(first_name)
# print(type(first_name))





# mypy

# nums: tuple[int, int, int] = (1, 2, 3, 4)
# print(nums)
# print(type(nums))


# nums: tuple[int, int, int, int] = (1, 2, 3, 4)
# print(nums)
# print(type(nums))



from typing import Any

student: dict[str, str | int] = {
  'name': 'John',
  'age': 20
}

print(student)
print(type(student), "\n")