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

# file = open("text.text", mode='w', encoding='utf-8')

# file.write("Hello, world!..")

# file.close()



# fruits = ['Banana', 'Grape', 'Apple', 'Chery']

# file = open("text.text", mode='w', encoding='utf-8')

# file.writelines(fruits)

# file.close()






fruits = ['Banana', 'Grape', 'Apple', 'Chery']

file = open("text.text", mode='w', encoding='utf-8')

# file.writelines(f"{fruit}\n" for fruit in fruits)
file.writelines('\n'.join(fruits))
# file.writelines(' '.join(fruits))

file.close()