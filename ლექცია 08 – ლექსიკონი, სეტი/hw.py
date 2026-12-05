#1
# numbers = [num for num in range(1, 21) if num % 3 == 2]

# print(numbers)


#2
# names = ["Nika", "Ana", "Giorgi", "Lika"]

# name_lengths = {name: len(name) for name in names}

# print(name_lengths)



#3
# numbers = [1, 2, 2, 3, 4, 4, 5]

# squares = {num ** 2 for num in numbers}

# print(squares)



#4
# products = {"apple", "banana", "orange", "Cherry", "grape", "Pear", "Watermelon"}

# product = input("Enter product: ").title()

# print("Product found" if product in products else "Product not found")



#5
# students = {
#   "Nika": 95,
#   "Ana": 88, 
#   "Giorgi": 73,
#   "Lika": 100,
#   "Saba": 67
# }

# excellent_students = {
#   name: score
#   for name, score in students.items()
#   if score > 89
# }

# print(excellent_students)




#6
# words = input("Enter sentence: ")

# for ch in ',.!?':
#   words = words.replace(ch, '')

# words = words.split()

# lengths = [len(word) for word in words]

# print(lengths)



#7
# list1 = input("Enter first list: ").split()
# list2 = input("Enter second list: ").split()

# common = set(list1) & set(list2)

# print(common)




#8
# numbers = [int(input(f"Enter integer {i}: ")) for i in range(1, 11)]

# result = {
#   'odd': [num for num in numbers if num % 2],
#   'even': [num for num in numbers if num % 2 == 0],
# }

# print(f"\n{result}")



#9
# text = input("Enter text: ")

# letters = {ch for ch in text if ch != ' '}

# print(letters)



#10
# students = {
#   "Nika": 95,
#   "Ana": 78,
#   "Giorgi": 60,
#   "Lika": 88
# }

# grades = {}

# for name, score in students.items():
#   if score >= 90:
#     grades[name] = "Exellent"
#   elif score >= 70:
#     grades[name] = "Good"
#   elif score >= 50:
#     grades[name] = "Average"
#   else:
#     grades[name] = "Poor"

# print(grades)




# Bonus
words = input("Enter text: ").split()

words_count = {word: words.count(word) for word in words}

print(words_count)


# word_counts = {}

# for word in words:
#   if word in word_counts:
#     word_counts[word] += 1
#   else:
#     word_counts[word] = 1

# print(word_counts)