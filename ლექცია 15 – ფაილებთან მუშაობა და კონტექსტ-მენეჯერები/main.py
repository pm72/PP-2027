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





import csv

with open("csv/data_w.csv", mode='r', encoding='utf-8') as file:
  reader = csv.DictReader(file, delimiter='|')

  for row in reader:
    print(row)