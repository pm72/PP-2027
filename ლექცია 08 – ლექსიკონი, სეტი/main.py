# # ლექცია 06-ის ერთ-ერთი დავალების ახსნა

# # მოცემულია სია scores = [56, 67, 90, 38, 40, 79]. შექმენით ახალი სია, სადაც დაემატება 60 ქულაზე მეტი მონაცემები.

# scores = [56, 67, 90, 38, 40, 79]

# # passed_scores = [score for score in scores if score > 60]

# passed_scores = [score if score > 60 else f"{score} failed" for score in scores]
# # საკმაოდ ჩახლართულია ასეთი კონსტრუქცია.
# # ჯობია ტრადიციული ხერხით მიდგომა

# print(passed_scores)



### ლექსიკონი – dict

# ცარიელი ლექსიკონი

# empty_dict = {}
# print(empty_dict, type(empty_dict))

# empty_dict = dict()
# print(empty_dict, type(empty_dict))




# მონაცემები ლექსიკონში
# scores = {'python': 90}
# print(scores)



# ბრჭყალები
# txt1 = "I'm learning Python"
# txt2 = 'I\'m learning Python'
# txt3 = "I'm learning \"Python\""




# გავაგრძელოთ ლექსიკონზე საუბარი
# scores = {'Python': 97, 'Java': 92, 'Javascript': 95, 'C++': 85}

# scores = {
#   'Python': 97,
#   'Java': 92,
#   'Javascript': 95,
#   'C++': 85,
# }

# print(scores)






# # ლექსიკონის შექმნის მეორე ვარიანტი – ფუნქცია dict()
# scores = dict(
#  Python=97,
#   Java=92,
#   Javascript=95,
#   cpp=85
# )

# print(scores)




# person = {
#   'name': 'John',
#   'age': 20,
#   'city': 'Tbilisi',
#   'scores': [78, 95, 87, 79, 83, 92, 88],
#   'is_active': True,
#   'hobbies': ("coding", "reading", "skiing")
# }

# print(person, "\n")

# print(person['name'])
# print(person['scores'])
# print(person['hobbies'])





# person = {
#   'name': 'John',
#   'age': 20,
#   'city': 'Tbilisi',
#   'scores': [78, 95, 87, 79, 83, 92, 88],
#   'is_active': True,
#   'hobbies': ("coding", "reading", "skiing")
# }

# print(person['name'])
# print(person['scores'])
# print(person['hobbies'])
# print(person['country'])





# person = {
#   'name': 'John',
#   'age': 20,
#   'city': 'Tbilisi',
#   'scores': [78, 95, 87, 79, 83, 92, 88],
#   'is_active': True,
#   'hobbies': ("coding", "reading", "skiing")
# }

# # print(person['name'])
# # print(person['scores'])
# # print(person['hobbies'])
# # print(person['country'])

# name = person.get('name')
# # name = person.get('name', 'not found')
# country = person.get('country')
# country = person.get('country', 'not found')

# print(name)
# print(country)





# person = {
#   'name': 'John',
#   'age': 20,
#   'city': 'Tbilisi',
#   'scores': [78, 95, 87, 79, 83, 92, 88],
#   'is_active': True,
#   'hobbies': ("coding", "reading", "skiing")
# }

# person['country'] = 'Georgia'

# print(person)


# მოდით, პატარა ლექსიკონი ავიღოთ და იქ ჩავამატოთ, უკეთ აღქმისთვის

# scores = {
#   'Python': 97,
#   'Java': 92,
# }

# scores['C++'] = 85
# scores['Java'] = 100

# print(scores)





# scores = {
#   'Python': 97,
#   'Java': 92,
# }

# scores.setdefault("C++", 85)
# scores.setdefault("Java", 100)

# print(scores)





# მონაცემების წაშლა

# მეთოდები .clear(). .pop() და ოპერატორი del

# scores = {
#   'Python': 97,
#   'Java': 92,
# }

# # scores.clear()

# del scores['Java']
# del scores

# print(scores)





# მეთოდები .pop() და .popitem()

# scores = {
#   'Python': 97,
#   'Java': 92,
# }

# popped = scores.pop('Java')
# print(scores)
# print(popped, "\n")


# popped = scores.pop('C++')   # KeyError: 'C++'

# popped = scores.pop('C++', None)
# print(scores)
# print(popped, "\n")


# popped_item = scores.popitem()
# print(scores)
# print(popped_item)





# შეგვიძლია ამ კორტეჟის განფუთვა `unpacking`:

# scores = {
#   'Python': 97,
#   'Java': 92,
# }

# language, score = scores.popitem()
# print(language)
# print(score)




# მეთოდები .keys(), .values(), .items(), ფუნქცია len(), ოპერატორი in

# scores = {
#   'Python': 97,
#   'Java': 92,
# }

# print(scores.keys())
# print(scores.values())
# print(scores.items(), "\n")

# print(len(scores), "\n")

# print("Python" in scores)
# print("JS" in scores)





# for ციკლი ლექსიკონში

# scores = {
#   'Python': 97,
#   'Java': 92,
#   'C++': 80,
# }

# for i in scores:    # for i in scores..keys():
#   print(i)

# print()

# for i in scores.values():
#   print(i)

# print()

# for i in scores.items():
#   print(i)





# ყველაზე ინფორმაციული მესამე შემთხვევაა. შეგვიძლია კორტეჟის განფუთვა გამოვიყენოთ:

# scores = {
#   'Python': 97,
#   'Java': 92,
#   'C++': 80,
# }

# for key, value in scores.items():
#   print(f"Key: {key}, Value: {value}")

# print()

# for language, score in scores.items():
#   print(f"Language: {language}, Score: {score}")

# print()

# # არაპითონური სტილი
# for i in scores:
#   print(f"Language: {i}, Score: {scores[i]}")





# # ლექსიკონის ჩართულობა – dict comprehension

# # list comprehesion
# arr = [i for i in range(31, 117) if i % 23 == 0]
# print(arr, "\n")


# # dict comprehension
# # dict = {key: value for key in range(1, 6)}
# dct = {str(i): i ** 2 for i in range(1, 6)}
# print(dct)

# dct = {str(i): i ** 2 for i in range(1, 6) if i % 2}
# print(dct)





# # ჩადგმული ლექსიკონები

# student = {
#   'name': "Anna",
#   'age': 20,
#   'scores': {
#     'Python': [97, 98, 100, 89, 100, 91],
#     'Java': (90, 100, 100, 88, 92, 93)
#   }
# }

# print(student, "\n")

# print(student['scores'])
# print(student['scores']['Python'])
# print(student['scores']['Java'], "\n")

# scores = student['scores']
# print(scores)
# print(scores['Python'])
# print(scores.get('Java'))
# print(scores.get('C++'))






# # დავთვალოთ საგნების ქულების საშუალო. 

# student = {
#   'name': "Anna",
#   'age': 20,
#   'scores': {
#     'Python': [97, 98, 100, 89, 100, 91],
#     'Java': (90, 100, 100, 88, 92, 93)
#   }
# }

# print(student['scores'])
# print(student['scores']['Python'])

# avg = sum(student['scores']['Python']) / len(student['scores']['Python'])
# print(round(avg, 2))

# avg = sum(student['scores']['Java']) / len(student['scores']['Java'])
# print(round(avg, 2))




# # გავაკეთოთ იგივე for ციკლით. დავამატოთ რამდენიმე საგანი.

# student = {
#   'name': "Anna",
#   'age': 20,
#   'scores': {
#     'Python': [97, 98, 100, 89, 100, 91],
#     'Java': (90, 100, 100, 88, 92, 93),
#     'C++': (89, 96, 63, 99, 100, 97),
#     'HTML/CSS': (100, 97, 98, 99, 96),
#     'Phisics': (85, 74, 96)
#   }
# }

# # for scores in person['scores']:
# #   print(scores)     # "Python  Java  C++  HTML/CSS  Phisics"

# print("\nStudent's Subject Averages")
# print('=' * 30)

# for language, scores in student['scores'].items():
#   # print(language, scores)
#   avg = round(sum(scores) / len(scores), 2)
#   print(f"{language}: {avg}")





# სტუდენტების საგნების საშუალო მაჩვენებლები

# students = [
#   {
#     'name': "Anna",
#     'qge': 20,
#     'id': '01821910008',
#     'scores': {
#       'Python': (97, 98, 100, 89, 100, 91),
#       'Java': (90, 100, 100, 88, 92, 93),
#       'C++': (89, 96, 63, 99, 100, 97),
#       'HTML/CSS': (100, 97, 98, 99, 96),
#       'Phisics': (85, 74, 96),
#     }
#   },
#   {
#     'name': "Kote",
#     'age': 19,
#     'id': '40020071808',
#     'scores': {
#       'Python': (80, 85, 77, 68, 87, 77),
#       'Java': (100, 95, 89, 47, 68, 50),
#       'C++': (100, 58, 69, 89, 71, 86),
#       'HTML/CSS': (88, 94, 79, 88, 93),
#       'Phisics': (75, 91, 82),
#     }
#   },
#   {
#     'name': "Kato",
#     'age': 23,
#     'id': '61626370019',
#     'scores': {
#       'Python': (100, 100, 97, 91, 99, 92),
#       'Java': (100, 100, 100, 99, 98, 100),
#       'C++': (100, 100, 95, 95, 97, 99),
#       'HTML/CSS': (100, 94, 97, 100, 99),
#       'Phisics': (100, 100, 100),
#     }
#   },
#   {
#     'name': "Giorgi",
#     'age': 21,
#     'id': '05690010059',
#     'scores': {
#       'Python': (97, 95, 89, 90, 94, 93),
#       'Java': (100, 92, 68, 74, 88, 94),
#       'C++': (90, 90, 87, 99, 96, 98),
#       'HTML/CSS': (100, 100, 97, 92, 96),
#       'Phisics': (80, 90, 97),
#     }
#   },
# ]

# # print(students)

# print("\nStudent's Subject Averages\n")

# for st in students:
#   # print(st, "\n")

#   print(st['name'])
#   print('-' * 30)

#   for language, scores in st['scores'].items():
#     avg = round(sum(scores) / len(scores), 2)

#     print(f"{language}: {avg}")

#   print("\n")





# # სეტი – set

# # ცარიელი სეტი

# empty_set = set()
# print(empty_set, type(empty_set), "\n")

# empty_set = {}
# print(empty_set, type(empty_set))




# # სეტის შექმნა
# languages = {'Python', 'Java', 'Python', 'C++', 'JavaScript', 'Swift', 'C++' 'Kotlin', 'PHP', 'C#', 'Java'}
# print(languages, type(languages))



# შესაძლებელია სიის, კორტეჟის კონვერტაცია სეტში და პირიქით.
# numbers = [1, 1, 3, 4, 5, 2, 2, 9, 7, 5]

# # unique_numbers = set(numbers)
# unique_numbers = list(set(numbers))

# print(unique_numbers)



# მონაცემების დამატება, განახლება და წაშლა სეტში

# numbers = {15, 21, 5, 48, 11}
# print("\nOriginal")
# print(numbers, "\n")

# print("Added some elements")
# numbers.add(100)
# numbers.add(150)
# numbers.add(0)
# numbers.add(15)
# print(numbers, "\n")

# print("Updated some elements")
# numbers.update([15, 20, 890])
# numbers.update((2026, 2000))
# numbers.update({'one': 'One'})
# numbers.update({'set', 'tuple', 'list'})
# print(numbers, "\n")

# print("Removed some elements")
# numbers.remove(100)
# # numbers.remove(100)     # KeyError: 100
# numbers.discard(0)
# numbers.discard(0)
# print(numbers, "\n")

# print('Popped some elements')
# numbers.pop()
# numbers.pop()
# print(numbers)






# # სეტის ჩართულობა – Set Comprehensions
# squares = {n ** 2 for n in range(1, 6)}
# print(squares)

# odds = {number for number in range(17, 43) if number % 2}
# print(odds)

# evens = {i for i in [15, 54, 23, 50, 11, 18] if i % 2 == 0}
# print(evens)





# # მათემატიკური ოპერაციები სეტზე
# set1 = {1, 2, 3, 4, 5}
# set2 = {3, 4, 5, 6, 7}

# # გაერთიანება – .union(), |
# print(set1.union(set2))
# print(set1 | set2)

# union_set = set1.union(set2)
# print(union_set)

# union_set = set1 | set2
# print(union_set)




# # თანაკვეთა – .intersection(), &, .intersection_update(), &=
# set1 = {1, 2, 3, 4, 5}
# set2 = {3, 4, 5, 6, 7}

# print(set1.intersection(set2))
# print(set1 & set2, "\n")

# set1.intersection_update(set2)    # set1 &= set2
# print(set1)




# # სხვაობა – .difference(), -, .difference_update(), -=
# set1 = {1, 2, 3, 4, 5}
# set2 = {3, 4, 5, 6, 7}

# print(set1.difference(set2))
# print(set1 - set2)
# print(set2 - set1)

# set1.difference_update(set2)    # set1 -= set2
# print(set1)




# # სიმეტრიული სხვაობა – symmetric_difference(), ^, symmetric_difference_update(), ^=
# set1 = {1, 2, 3, 4, 5}
# set2 = {3, 4, 5, 6, 7}

# print(set1.symmetric_difference(set2))
# print(set1 ^ set2)

# set1.symmetric_difference_update(set2)    # set1 ^= set2
# print(set1)




# P.S. ლექსიკონების გაერთიანება საკმაოდ იშვიათად გვხვდება
person1 = {'name': 'John', 'age': 22}
person2 = {'name': 'Tom', 'city': 'Boston'}

person1.update(person2)
print(person1)
print(person2)