# ოოპ

# შესავალი

# def test():
#   ...


# # ===================
# num1 = 10
# num2 = 2.47
# greeting = "Hello"

# print(type(num1))
# print(type(num2))
# print(type(greeting))
# print(test)




# შევქმნათ მარტივი კლასი Cat.

# class Cat:
#   ...


# # ===================
# a_cat = Cat()
# another_cat = Cat()

# print(a_cat)
# print(another_cat, "\n")







# ატრიბუტები

# class Cat:
#   ...


# # ===================
# a_cat = Cat()
# another_cat = Cat()

# print(a_cat)
# print(another_cat, "\n")

# a_cat.age = 3
# a_cat.name = "Mr. Fuzzybuttons"
# a_cat.namesis = another_cat

# print(a_cat.age)
# print(a_cat.name)
# print(a_cat.namesis, "\n")

# # print(a_cat.namesis.name)   # AttributeError: 'Cat' object has no attribute 'name'

# a_cat.namesis.name = "Mr. Bigglesworth"

# print(a_cat.namesis.name)

# print(another_cat.name)
# # print(another_cat.age)      # AttributeError: 'Cat' object has no attribute 'age'

# print(id(another_cat))
# print(id(a_cat.namesis))




# კლასის ატრიბუტები

# class Car:
#   wheels_count = 4      # კლასის ატრიბუტი
#   steering_wheel = 1    # კლასის ატრიბუტი


# # ================
# car1 = Car()
# print(car1.wheels_count)
# print(car1.steering_wheel)
# print(id(car1))
# print(type(car1))

# print(f"\n{'*' * 40}\n")

# car2 = Car()
# print(car2.wheels_count)
# print(car2.steering_wheel)
# print(id(car2))
# print(type(car2))




# num1 = 10
# num2 = 2.47
# greeting = "Hello friends..."

# print(type(num1))
# print(type(num2))
# print(type(greeting))




# მეთოდები

# class Car:
#   wheels_count = 4
#   steering_wheel = 1


#   def start(self):
#     print("Car started")


#   def turn_left(self):
#     print("Car turned left")


#   def turn_right(self):
#     print("Car turned right")


#   def stop(self):
#     print("Car stoped")


# # ================
# car1 = Car()
# car1.start()
# car1.turn_left()
# car1.turn_right()
# car1.stop()

# print(f"\n{'*' * 40}\n")

# car2 = Car()
# car2.start()
# car2.turn_left()
# car2.turn_right()
# car2.stop()




# __int__() მეთოდი

# class Car:
#   wheels_count = 4
#   steering_wheel = 1


#   def __init__(self, brand_name, color):
#     self.brand_name = brand_name    # ობიექტის, კლასის ეგზემპლარის ატრიბუტი
#     self.color = color              # ობიექტის, კლასის ეგზემპლარის ატრიბუტი


#   def start(self):
#     print(f"{self.brand_name} started")


#   def turn_left(self):
#     print(f"{self.brand_name} turned left")


#   def turn_right(self):
#     print(f"{self.brand_name} turned right")


#   def stop(self):
#     print(f"{self.brand_name} stoped")


# # ===============
# car1 = Car("BMW", "Black")
# print(car1.wheels_count)
# print(car1.steering_wheel)
# car1.start()
# print(car1.brand_name)
# print(car1.color)

# print(f"\n{'*' * 40}\n")

# car2 = Car("Mercedes", "White")
# print(car2.wheels_count)
# print(car2.steering_wheel)
# car2.start()
# print(car2.brand_name)
# print(car2.color)




# მონაცემების შეცვლა ატრიბუტებში

# class Car:
#   wheels_count = 4
#   steering_wheel = 1


#   def __init__(self, brand_name, color):
#     self.brand_name = brand_name    # ობიექტის, კლასის ეგზემპლარის ატრიბუტი
#     self.color = color              # ობიექტის, კლასის ეგზემპლარის ატრიბუტი


#   def start(self):
#     print(f"{self.brand_name} started")


#   def turn_left(self):
#     print(f"{self.brand_name} turned left")


#   def turn_right(self):
#     print(f"{self.brand_name} turned right")


#   def stop(self):
#     print(f"{self.brand_name} stoped")


# # =====================
# car1 = Car("BMW", "Black")

# car1.wheels_count = 3
# print(car1.wheels_count)

# print(f"\n{'*' * 40}\n")

# car2 = Car("Mercedes", "White")

# print(car2.wheels_count)




# კლასის ობიექტებს მივწვდეთ კლასიდან და არა ობიექტიდან

# class Car:
#   wheels_count = 4
#   steering_wheel = 1


#   def __init__(self, brand_name, color):
#     self.brand_name = brand_name    # ობიექტის, კლასის ეგზემპლარის ატრიბუტი
#     self.color = color              # ობიექტის, კლასის ეგზემპლარის ატრიბუტი


#   def start(self):
#     print(f"{self.brand_name} started")


#   def turn_left(self):
#     print(f"{self.brand_name} turned left")


#   def turn_right(self):
#     print(f"{self.brand_name} turned right")


#   def stop(self):
#     print(f"{self.brand_name} stoped")


# # =====================
# Car.steering_wheel = 2

# car1 = Car("BMW", "Black")
# print(car1.steering_wheel)

# print(f"\n{'*' * 40}\n")

# car2 = Car("Mercedes", "White")
# print(car2.steering_wheel)







# class Car:
#   wheels_count = 4
#   steering_wheel = 1


#   def __init__(self, brand_name, color):
#     self.brand_name = brand_name    # ობიექტის, კლასის ეგზემპლარის ატრიბუტი
#     self.color = color              # ობიექტის, კლასის ეგზემპლარის ატრიბუტი


#   def start(self):
#     print(f"{self.brand_name} started")


#   def turn_left(self):
#     print(f"{self.brand_name} turned left")


#   def turn_right(self):
#     print(f"{self.brand_name} turned right")


#   def stop(self):
#     print(f"{self.brand_name} stoped")


# # =====================
# Car.steering_wheel = 2

# car1 = Car("BMW", "Black")

# car1.wheels_count = 5
# car1.color = "Silver"

# print(car1.wheels_count)
# print(car1.steering_wheel)
# print(car1.brand_name)
# print(car1.color)

# print(f"\n{'*' * 40}\n")

# car2 = Car("Mercedes", "Red")

# car2.brand_name = "Mazda"

# print(car2.wheels_count)
# print(car2.steering_wheel)
# print(car2.brand_name)
# print(car2.color)




# import csv

# csv.DictWriter()



# title = "My blog"
# title.




# მაგალითი.
# შევქმნათ სტუდენტის კლასი ატრიბუტებითა და მეთოდებით.

# class Student:
#   university = "It Academy Step"


#   def __init__(self, name, age):
#     self.name = name
#     self.age = age
#     self.courses = []
#     self.gpa = 0
#     self.year = 1


# # ===============
# print(f"\n{'=' * 40}")

# student1 = Student("Dato", 20)
# print(student1.university)
# print(student1.name)
# print(student1.age)

# print(f"\n{'=' * 40}")

# student2 = Student("Ana", age=21)
# print(student2.university)

# print(f"\n{'=' * 40}")

# student3 = Student(name="Giorgi", age=22)
# print(student3.university)

# print(f"\n{'=' * 40}")

# student4 = Student("Elene", 19)
# print(student4.university)





# კლასის გარეთ ამდენი ბეჭდვის ფუნქცია `print` რომ გვიწერია არ არის კარგი მიდგომა.
# ჯობია კლასში შესაბამისი მეთოდი აღვწეროთ და კლასის გარედან გამოვიძახოთ.

# class Student:
#   university = "It Academy Step"


#   def __init__(self, name, age):
#     self.name = name
#     self.age = age
#     self.courses = []
#     self.gpa = 0
#     self.year = 1


#   def display(self):
#     print(f"\n{'=' * 40}\n")
#     print(f"University: {self.university}")
#     print(f"Name: {self.name}")
#     print(f"Age: {self.age}")
#     print(f"Courses: {self.courses}")
#     print(f"Gpa: {self.gpa}")
#     print(f"Year: {self.year}")


# # ===============
# student1 = Student("Dato", 20)
# student1.display()

# student2 = Student("Ana", age=21)
# student2.display()

# student3 = Student(name="Giorgi", age=22)
# student3.display()

# student4 = Student("Elene", 19)
# student4.display()





# როგორც ხედავთ კურსები, `Gpa` და წელი ყველასთვის საერთოა. კლასში დავამატოთ შესაბამისი მეთოდები ცარიელი მონაცემების შესავსებად.

# import sys

# class Student:
#   university = "It Academy Step"


#   def __init__(self, name, age):
#     self.name = name
#     self.age = age
#     self.courses = []
#     self.gpa = 0
#     self.year = 1


#   def display(self):
#     print(f"\n{'=' * 40}\n")
#     print(f"University: {self.university}")
#     print(f"Name: {self.name}")
#     print(f"Age: {self.age}")
#     print(f"Courses: {self.courses}")
#     print(f"Gpa: {self.gpa}")
#     print(f"Year: {self.year}")


#   def add_course(self, course):
#     if course not in self.courses:
#       self.courses.append(course)
#     else:
#       print(f"{course} is already addedd")
#       sys.exit()


# # ===============
# student1 = Student("Dato", 20)
# student1.add_course("Python")
# student1.add_course("Java")
# # student1.add_course("Java")       # Java is already addedd
# student1.display()

# student2 = Student("Ana", age=21)
# student2.display()

# student3 = Student(name="Giorgi", age=22)
# student3.display()

# student4 = Student("Elene", 19)
# student4.display()





# Student კლასის ობიექტების სია

import sys

class Student:
  university = "It Academy Step"


  def __init__(self, name, age):
    self.name = name
    self.age = age
    self.courses = []
    self.gpa = 0
    self.year = 1


  def display(self):
    print(f"\n{'=' * 40}\n")
    print(f"University: {self.university}")
    print(f"Name: {self.name}")
    print(f"Age: {self.age}")
    print(f"Courses: {self.courses}")
    print(f"Gpa: {self.gpa}")
    print(f"Year: {self.year}")


  def add_course(self, course):
    if course not in self.courses:
      self.courses.append(course)
    else:
      print(f"{course} is already addedd")
      sys.exit()


# ===============
students_data = [
  (1, 'Dato', 20),
  (2, 'Ana', 21),
  (3, 'Giorgi', 22),
  (4, 'Elene', 19),
]

students = []

for student in students_data:
  st = Student(student[1], student[2])
  students.append(st)

  # students.append(Student(student[1], student[2]))


print(students, "\n")

for st in students:
  # print(st.name, st.courses)

  if st.age > 21:
    st.add_course('C++')
    st.add_course('C#')

  if st.gpa > 3.1:
    st.add_course('Ruby')

  st.display()
