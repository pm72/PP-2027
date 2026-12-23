# ფაილიდან წაკითხვა

# file = open("test.txt", mode='r', encoding='utf-8')
# # data = file.read()
# # data = file.readline()
# data = file.readlines()

# file.close()

# print(data)

# # file.read()     # ValueError: I/O operation on closed file.





# # ფაილის შექმნა

# file = open("create_file.txt", mode='x', encoding='utf-8')

# file.close()




# ფაილში ჩაწერა

# mode='w' რეჟიმი

# file = open("text.txt", mode='w', encoding='utf-8')

# file.write("Hello, world!..")

# file.close()



# fruits = ['Banana', 'Grape', 'Apple', 'Chery']

# file = open("text.txt", mode='w', encoding='utf-8')

# file.writelines(fruits)

# file.close()






# fruits = ['Banana', 'Grape', 'Apple', 'Chery']

# file = open("text.txt", mode='w', encoding='utf-8')

# # file.writelines(f"{fruit}\n" for fruit in fruits)
# # file.writelines(' '.join(fruits))
# file.writelines('\n'.join(fruits) + "\n")

# file.close()






# # mode='a' რეჟიმი

# languages = ['Python', 'Java', 'C++', 'JavaScript', 'C#']

# file = open("text.txt", mode='a', encoding='utf-8')

# # file.writelines('\n'.join(languages) + "\n")

# # print(file.read())    # io.UnsupportedOperation: not readable
# print(file.readable())
# print(file.writable())

# file.close()





# # mode='r+' და mode='w+' რეჟიმები

# # file = open("text.txt", mode='r+', encoding='utf-8')
# file = open("text.txt", mode='w+', encoding='utf-8')

# print(file.readable())
# print(file.writable())

# file.close()






# # რადგან ფაილი ცარიელი, რაიმე ინფორმაცია ჩავწეროთ...

# file = open("text.txt", mode='r+', encoding='utf-8')

# file.write("Hello, world!..\n")

# file.close()




# with კონტექსტ-მენეჯერი

# with open("text.txt", mode='r', encoding='utf-8', newline='') as file:
#   data = file.read()

# print(data)

# # file.read()     # ValueError: I/O operation on closed file.






# with open("text.txt", mode='a+', encoding='utf-8') as file:
#   file.write("Python programming\n")




# # try .. except

# try:
#   with open("text1.txt", mode='r', encoding='utf-8', newline='') as file:
#     data = file.read()
# except FileNotFoundError:
#   print("File not found")




# CSV ფაილები

# import csv

# with open("data.csv", mode='r', encoding='utf-8') as file:
#   reader = csv.reader(file)

#   # print(reader)
#   # print(*reader)
#   # print(list(reader))

#   for row in reader:
#     # print(row)
#     print(row[0], row[1], row[2], row[3])




# მონაცემებოს ჩაწერა

# import csv

# people = [
#   ['jone', 20],
#   ['Ann', 21],
#   ['Bob', 19],
#   ['Alice', 21],
# ]

# with open("csv/test.csv", mode='w', encoding='utf-8', newline='') as file:
#   writer = csv.writer(file)

#   writer.writerow(['Name', 'Age'])
#   writer.writerows(people)




# import csv

# header = ('Name', 'Age')

# people = (
#   ('jone', 20),
#   ('Ann', 21),
#   ('Bob', 19),
#   ('Alice', 21),
# )

# with open("csv/test.csv", mode='w', encoding='utf-8', newline='') as file:
#   writer = csv.writer(file)

#   writer.writerow(header)
#   writer.writerows(people)





# import csv

# header = ('Name', 'Age')

# people = (
#   ('Name', 'Age'),
#   ('jone', 20),
#   ('Ann', 21),
#   ('Bob', 19),
#   ('Alice', 21),
# )

# with open("csv/test.csv", mode='w', encoding='utf-8', newline='') as file:
#   writer = csv.writer(file)

#   writer.writerows(people)





# import csv

# with open("csv/test.csv", mode='r', encoding='utf-8') as file:
#   reader = csv.reader(file)

#   for row in reader:
#     print(row[0], row[1], type(row[1]))





# # ლექსიკონი – .DictReader()

# import csv

# with open("csv/data.csv", mode='r', encoding='utf-8') as file:
#   reader = csv.DictReader(file, delimiter=',')

#   for row in reader:
#     print(row)







# ლექსიკონი – .DictWriter()

# import csv

# with open("csv/data_w.csv", mode='w', encoding='utf-8', newline='') as file:
#   writer = csv.DictWriter(file, fieldnames=('id', 'name', 'age'), delimiter='|')

#   writer.writeheader()






# თუმცა, შესაძლებელია და უკეთესია დასახელებები (`header`) ცალკე სიაში ან კორტეჟში მოვათავსო.

# import csv

# header = ('id', 'name', 'age')
# people = (
#   {'id': 1, 'name': 'John', 'age': 25},
#   {'id': 8, 'name': 'Ann', 'age': 23},
#   {'id': 19, 'name': 'Mishael', 'age': 18},
#   {'id': 44, 'name': 'Jany', 'age': 25},
# )

# with open("csv/data_w.csv", mode='w', encoding='utf-8', newline='') as file:
#   writer = csv.DictWriter(file, fieldnames=header, delimiter='|')

#   writer.writeheader()
#   writer.writerows(people)









# import csv

# people = (
#   {'id': 1, 'name': 'John', 'age': 25},
#   {'id': 8, 'name': 'Ann', 'age': 23},
#   {'id': 19, 'name': 'Mishael', 'age': 18},
#   {'id': 44, 'name': 'Jany', 'age': 25},
# )

# with open("csv/data_w.csv", mode='w', encoding='utf-8', newline='') as file:
#   writer = csv.DictWriter(file, fieldnames=people[0].keys(), delimiter='|')

#   writer.writeheader()
#   writer.writerows(people)





# import csv

# with open("csv/data_w.csv", mode='r', encoding='utf-8') as file:
#   reader = csv.DictReader(file, delimiter='|')

#   for row in reader:
#     print(row)




# პროგრამას შევაქმნევინოთ csv ფაილი files დირექტორიაში (გამოვიყენოთ os მოდული და mkdir/makedirs ფუნქცია).

# writer ობიექტი – მონაცემების ჩაწერა CSV ფაილში

# შევქმნათ სიის/კორტეჟის სტრუქტურა და ჩავწეროთ ფაილში.
# head = ('Name', 'Subject', 'Score')
# data = (
#   ('John', 'Python', 89),
#   ('Jane', 'Python', 85),
#   ('Tim', 'Java', 98),
#   ('Tom', 'HTML/CSS', 78),
# )

# import os, csv

# folder = "files\\csv"
# filename = "data1.csv"

# # დირექტორიის შექმნა
# os.makedirs(folder, exist_ok=True)
# filename = os.path.join(folder, filename)

# head = ('Name', 'Subject', 'Score')
# data = (
#   ('John', 'Python', 89),
#   ('Jane', 'Python', 85),
#   ('Tim', 'Java', 98),
#   ('Tom', 'HTML/CSS', 78),
# )

# with open(filename, mode='w', encoding='utf-8', newline='') as file:
#   writer = csv.writer(file)

#   writer.writerow(head)
#   writer.writerows(data)





# reader ობიექტი – მონაცემების წაკითხვა CSV ფაილიდან

# import os, csv

# folder = "files\\csv"
# filename = "data1.csv"

# # დირექტორიის შექმნა
# os.makedirs(folder, exist_ok=True)
# filename = os.path.join(folder, filename)

# with open(filename, mode='r', encoding='utf-8') as file:
#   reader = csv.reader(file)

#   print(reader, "\n")

#   for row in reader:
#     # print(row)

#     print(f"  {row[0]:<15}{row[1]:<20}{row[2]}")
#     print("-" * 44)





# Dictwriter ობიექტი – ლექსიკონის ჩაწერა ფაილში

# data = (
#   {'name': 'Dato', 'age': 25, 'phone': "555 80 70 50"},
#   {'name': 'Nika', 'age': 23, 'phone': "595 15 18 21"},
#   {'name': 'Koba', 'age': 27, 'phone': "557 98 97 96"},
#   {'name': 'Lika', 'age': 22, 'phone': "599 90 95 00"},
# )


# import os, csv

# folder = "files\\csv"
# filename = "data2.csv"

# # დირექტორიის შექმნა
# os.makedirs(folder, exist_ok=True)
# filename = os.path.join(folder, filename)

# data = (
#   {'name': 'Dato', 'age': 25, 'phone': "555 80 70 50"},
#   {'name': 'Nika', 'age': 23, 'phone': "595 15 18 21"},
#   {'name': 'Koba', 'age': 27, 'phone': "557 98 97 96"},
#   {'name': 'Lika', 'age': 22, 'phone': "599 90 95 00"},
# )

# with open(filename, mode='w', encoding='utf-8', newline='') as file:
#   writer = csv.DictWriter(file, fieldnames=data[0].keys())

#   writer.writeheader()
#   writer.writerows(data)
#   writer.writerow(
#     {
#       'name': 'Elene',
#       'age': 22,
#       'phone': '558 20 57 41'
#     }
#   )





# DictReader()ობიექტი – მონაცემების წაკითხვა ფაილიდან

import os, csv

folder = "files\\csv"
filename = "data2.csv"

# დირექტორიის შექმნა
os.makedirs(folder, exist_ok=True)
filename = os.path.join(folder, filename)

try:
  with open(filename, mode='r', encoding='utf-8') as file:
    # reader = csv.DictReader(file)
    reader = tuple(csv.DictReader(file))

    # print(reader, "\n")

    head = tuple(reader[0].keys())

    print(f"\n  {head[0]:<15}{head[1]:<10}{head[2]}")
    print("-" * 41)

    for row in reader:
      # print(row)

      print(f"  {row['name']:<15}{row['age']:<10}{row['phone']}")
      print("-" * 41)
except FileNotFoundError:
  print(f"File '{filename}' not found")