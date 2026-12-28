# მრავლობითი მემკვიდრეობა – Multiple Inheritance

# class Father:
#   eye_color = "brown"


#   def sing(self):
#     print("Can sing")


# class Mother:
#   hair_color = "blonde"


#   def dance(self):
#     print("Can dance")


# class Child(Father, Mother):
#   def __init__(self, name, age):
#     self.name = name
#     self.age = age


#   def talk(self):
#     print(f"Hi, my name is {self.name} and I am {self.age} years old")


# # ===============
# c = Child("John", 23)

# print(c.eye_color)
# print(c.hair_color)

# c.sing()
# c.dance()
# c.talk()







# class Father:
#   def __init__(self, eye_color):
#     self.eye_color = "brown"


#   def sing(self):
#     print("Can sing")


# class Mother:
#   def __init__(self, hair_color):
#     self.hair_color = 'blonde'


#   def dance(self):
#     print("Can dance")


# class Child(Father, Mother):
#   def __init__(self, eye_color, hair_color, name, age):
#     # super().__init__(eye_color, hair_color)

#     Father.__init__(self, eye_color)
#     Mother.__init__(self, hair_color)
    
#     self.name = name
#     self.age = age


#   def talk(self):
#     print(f"Hi, my name is {self.name} and I am {self.age} years old")


# # ===============
# c1 = Child("green", "black", "John", 24)

# print(c1.eye_color)
# print(c1.hair_color)





# მშობელ კლასების კონსტრუქტორში აღწერილი ობიექტის ატრიბუტები მაქვს ნაგულისხმევი: eye_color = 'brown' და hair_color = 'blonde'. ტერმინალში ამიტომაც ვხედავთ მშობელი კლასების ატრიბუტების შესაბამის მნიშვნელობებს.

# შევცვალოთ მშობელი კლასის კონსტრუქტორებში გადაცემული ნაგულისხმები ატრიბუტები სავალდებულო ატრიბუტებად.


# class Father:
#   def __init__(self, eye_color='brown'):
#     self.eye_color = eye_color


#   def sing(self):
#     print("Can sing")


# class Mother:
#   def __init__(self, hair_color='blonde'):
#     self.hair_color = hair_color


#   def dance(self):
#     print("Can dance")


# class Child(Father, Mother):
#   def __init__(self, eye_color, hair_color, name, age):
#     Father.__init__(self, eye_color)
#     Mother.__init__(self, hair_color)
    
#     self.name = name
#     self.age = age


#   def talk(self):
#     print(f"Hi, my name is {self.name} and I am {self.age} years old")


# # ===============
# c1 = Child("green", "black", "John", 24)

# print(c1.eye_color)
# print(c1.hair_color)






# c1 = Child("green", "black", "John", 24) 

# შევცვალოთ

# c1 = Child("John", 24)

# შვილობილმა კლასმა მშობელი კლასების შესაბამისი ატრიბუტები აიღოს brown და blonde.

# class Father:
#   def __init__(self, eye_color='brown'):
#     self.eye_color = eye_color


#   def sing(self):
#     print("Can sing")


# class Mother:
#   def __init__(self, hair_color='blonde'):
#     self.hair_color = hair_color


#   def dance(self):
#     print("Can dance")


# class Child(Father, Mother):
#   def __init__(self, name, age, eye_color=None, hair_color=None):
#     Father.__init__(self, eye_color) if eye_color is not None else Father.__init__(self)
#     Mother.__init__(self, hair_color) if hair_color is not None else Mother.__init__(self)
    
#     self.name = name
#     self.age = age


#   def talk(self):
#     print(f"Hi, my name is {self.name} and I am {self.age} years old")


# # ===============
# c1 = Child("John", 24, "green", "black")
# print(c1.eye_color)
# print(c1.hair_color, "\n")

# c2 = Child("Ann", 21)
# print(c2.eye_color)
# print(c2.hair_color)






# ახლა გამოვიყენოთ კლასების იერარქია.

# შევქმნათ GrandFather კლასი, რომელიც იქნება Father კლასის მშობელი, აღვწეროთ რაიმე მეთოდი და შვილობილ კლასში გამოვიყენოთ

# class GrandFather:
#   def represent(self):
#     print("represent")


# class Father(GrandFather):
#   def __init__(self, eye_color='brown'):
#     self.eye_color = eye_color


#   def sing(self):
#     print("Can sing")


# class Mother:
#   def __init__(self, hair_color='blonde'):
#     self.hair_color = hair_color


#   def dance(self):
#     print("Can dance")


# class Child(Father, Mother):
#   def __init__(self, name, age, eye_color=None, hair_color=None):
#     Father.__init__(self, eye_color) if eye_color is not None else Father.__init__(self)
#     Mother.__init__(self, hair_color) if hair_color is not None else Mother.__init__(self)
    
#     self.name = name
#     self.age = age


#   def talk(self):
#     print(f"Hi, my name is {self.name} and I am {self.age} years old")


# # ===============
# c1 = Child("John", 24, "green", "black")
# print(c1.eye_color)
# print(c1.hair_color)
# c1.represent()





# გავიხსენოთ პოლიმორფიზმი

# class GrandFather:
#   def represent(self):
#     print("GrandFather")


# class Father(GrandFather):
#   def __init__(self, eye_color='brown'):
#     self.eye_color = eye_color


#   def represent(self):
#     print("Father")


#   def sing(self):
#     print("Can sing")


# class Mother:
#   def __init__(self, hair_color='blonde'):
#     self.hair_color = hair_color


#   def represent(self):
#     print("Mother")


#   def dance(self):
#     print("Can dance")


# class Child(Father, Mother):
#   def __init__(self, name, age, eye_color=None, hair_color=None):
#     Father.__init__(self, eye_color) if eye_color is not None else Father.__init__(self)
#     Mother.__init__(self, hair_color) if hair_color is not None else Mother.__init__(self)
    
#     self.name = name
#     self.age = age


#   def represent(self):
#     print("Child")


#   def talk(self):
#     print(f"Hi, my name is {self.name} and I am {self.age} years old")


# # ===============
# c1 = Child("John", 24, "green", "black")

# c1.represent()




# represent მეთოდი დავაკომენტაროთ შვილობილ კლასში და ვნახოთ რა დაიბეჭდება

# class GrandFather:
#   def represent(self):
#     print("GrandFather")


# class Father(GrandFather):
#   def __init__(self, eye_color='brown'):
#     self.eye_color = eye_color


#   def represent(self):
#     print("Father")


#   def sing(self):
#     print("Can sing")


# class Mother:
#   def __init__(self, hair_color='blonde'):
#     self.hair_color = hair_color


#   def represent(self):
#     print("Mother")


#   def dance(self):
#     print("Can dance")


# class Child(Father, Mother):
#   def __init__(self, name, age, eye_color=None, hair_color=None):
#     Father.__init__(self, eye_color) if eye_color is not None else Father.__init__(self)
#     Mother.__init__(self, hair_color) if hair_color is not None else Mother.__init__(self)
    
#     self.name = name
#     self.age = age


#   # def represent(self):
#   #   print("Child")


#   def talk(self):
#     print(f"Hi, my name is {self.name} and I am {self.age} years old")


# # ===============
# c1 = Child("John", 24, "green", "black")

# c1.represent()





# ახლა `Father` კლასშიც იგიევ გავაკეთოთ

# class GrandFather:
#   def represent(self):
#     print("GrandFather")


# class Father(GrandFather):
#   def __init__(self, eye_color='brown'):
#     self.eye_color = eye_color


#   # def represent(self):
#   #   print("Father")


#   def sing(self):
#     print("Can sing")


# class Mother:
#   def __init__(self, hair_color='blonde'):
#     self.hair_color = hair_color


#   def represent(self):
#     print("Mother")


#   def dance(self):
#     print("Can dance")


# class Child(Father, Mother):
#   def __init__(self, name, age, eye_color=None, hair_color=None):
#     Father.__init__(self, eye_color) if eye_color is not None else Father.__init__(self)
#     Mother.__init__(self, hair_color) if hair_color is not None else Mother.__init__(self)
    
#     self.name = name
#     self.age = age


#   # def represent(self):
#   #   print("Child")


#   def talk(self):
#     print(f"Hi, my name is {self.name} and I am {self.age} years old")


# # ===============
# c1 = Child("John", 24, "green", "black")

# c1.represent()




# GrandFather კლასშიც დავაკომენტაროთ იგივე მეთოდი

# class GrandFather:
#   # def represent(self):
#   #   print("GrandFather")
  
#   ...


# class Father(GrandFather):
#   def __init__(self, eye_color='brown'):
#     self.eye_color = eye_color


#   # def represent(self):
#   #   print("Father")


#   def sing(self):
#     print("Can sing")


# class Mother:
#   def __init__(self, hair_color='blonde'):
#     self.hair_color = hair_color


#   def represent(self):
#     print("Mother")


#   def dance(self):
#     print("Can dance")


# class Child(Father, Mother):
#   def __init__(self, name, age, eye_color=None, hair_color=None):
#     Father.__init__(self, eye_color) if eye_color is not None else Father.__init__(self)
#     Mother.__init__(self, hair_color) if hair_color is not None else Mother.__init__(self)
    
#     self.name = name
#     self.age = age


#   # def represent(self):
#   #   print("Child")


#   def talk(self):
#     print(f"Hi, my name is {self.name} and I am {self.age} years old")


# # ===============
# c1 = Child("John", 24, "green", "black")

# c1.represent()





# საქმე გვაქვს კლასების გამოძახების თამნიმდევრობასთან – `MRO(Method Resolution Order)`

# class Child(Father, Mother): აღწერაში შვილობილ კლასს გადაეცემა ორი მშობელი კლასი ასეთი თანმიმდევრობით:

# 1. Father
# 2. Fateher მშობელი კლას(ებ)ი, ამ შემთხვევაში GrandFather
# 3. Mother
# 4. object

# შესაძლებელია ეს თანმიმდევრობა დავბეჭდოთ

# class GrandFather:
#   # def represent(self):
#   #   print("GrandFather")
  
#   ...


# class Father(GrandFather):
#   def __init__(self, eye_color='brown'):
#     self.eye_color = eye_color


#   # def represent(self):
#   #   print("Father")


#   def sing(self):
#     print("Can sing")


# class Mother:
#   def __init__(self, hair_color='blonde'):
#     self.hair_color = hair_color


#   def represent(self):
#     print("Mother")


#   def dance(self):
#     print("Can dance")


# class Child(Father, Mother):
#   def __init__(self, name, age, eye_color=None, hair_color=None):
#     Father.__init__(self, eye_color) if eye_color is not None else Father.__init__(self)
#     Mother.__init__(self, hair_color) if hair_color is not None else Mother.__init__(self)
    
#     self.name = name
#     self.age = age


#   # def represent(self):
#   #   print("Child")


#   def talk(self):
#     print(f"Hi, my name is {self.name} and I am {self.age} years old")


# # ===============
# c1 = Child("John", 24, "green", "black")

# c1.represent()

# print()

# print(Child.mro(), "\n")
# print(Child.__mro__, "\n")




# პრეზენტაციიდან წამოვიღოთ კლასები და ვისაუბროთ რა განსხვავებაა აქ

# class A:
#   def Method(self):
#     print('A')


# class B(A):
#   def method(self):
#     print('B')


# class C(A):
#   def method(self):
#     print('C')


# class D(B, C):
#   def method(self):
#     ...


# # =================
# print(D.__mro__)



#   #     A
#   #   /  \
#   #  B    C
#   #   \  /
#   #    D




# აბსტრაქტული კლასები – Abstract Base Classes

from abc import ABC, abstractmethod

class Shape(ABC):
  @abstractmethod
  def area(self):
    ...


  @abstractmethod
  def perimeter(self):
    ...


class Circle(Shape):
  def __init__(self, radius):
    self.radius = radius


  def area(self):
    return 3.14 * self.radius ** 2


  def perimeter(self):
    return 2 * 3.14 * self.radius


class Rectangle(Shape):
  def __init__(self, width, height):
    self.width = width
    self.height = height


  def area(self):
    return self.width * self.height


  def perimeter(self):
    return 2 * (self.width + self.height)


class Trainglw(Shape):
  def __init__(self, a, b, c):
    self.a = a
    self.b = b
    self.c = c


  def area(self):
    p = self.perimeter() / 2

    return (p * (p - self.a) * (p - self.b) * (p - self.c)) ** 0.5


  def perimeter(self):
    return self.a + self.b + self.c


# ==================
circle1 = Circle(5)
print("Circle area:", circle1.area())
print("Circumference:", circle1.perimeter(), "\n")

rect1 = Rectangle(20, 10)
print("Rectangle area:", rect1.area())
print("Rectangle perimeter:", rect1.perimeter(), "\n")

triangle1 = Trainglw(3, 4, 5)
print("Triangle area:", triangle1.area())
print("Treinagle perimeter:", triangle1.perimeter(), "\n")