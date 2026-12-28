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

class Father:
  def __init__(self, eye_color='brown'):
    self.eye_color = eye_color


  def sing(self):
    print("Can sing")


class Mother:
  def __init__(self, hair_color='blonde'):
    self.hair_color = hair_color


  def dance(self):
    print("Can dance")


class Child(Father, Mother):
  def __init__(self, name, age, eye_color=None, hair_color=None):
    Father.__init__(self, eye_color) if eye_color is not None else Father.__init__(self)
    Mother.__init__(self, hair_color) if hair_color is not None else Mother.__init__(self)
    
    self.name = name
    self.age = age


  def talk(self):
    print(f"Hi, my name is {self.name} and I am {self.age} years old")


# ===============
c1 = Child("John", 24, "green", "black")
print(c1.eye_color)
print(c1.hair_color, "\n")

c2 = Child("Ann", 21)
print(c2.eye_color)
print(c2.hair_color)