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

scores = {
  'Python': 97,
  'Java': 92,
}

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





scores = {
  'Python': 97,
  'Java': 92,
  'C++': 80,
}

for language, score in scores.items():
  print(language, score)