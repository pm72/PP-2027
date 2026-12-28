# class GrandFather:
#   def represent(self):
#     print("represent")


# class Father(GrandFather):
#   def __init__(self, eye_color='brown'):
#     self.eye_color = eye_color


#   def represent(self, x):
#     return x ** 2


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
# print(c1.represent(5))

# # GrandFather-ის represent() მეთოდის გამოძახება c1 ობიექტიდან
# GrandFather.represent(c1)
# super(Father, c1).represent()

# print()

# print(Child.mro(), "\n")
# print(Child.__mro__)






class GrandFather:
  def __init__(self, pension):
    self.pension = pension


  def represent(self):
    print(f"My pension is {self.pension} GEL")


class Father(GrandFather):
  def __init__(self, pension, eye_color='brown'):
    super().__init__(pension)

    self.eye_color = eye_color


  def represent(self, x):
    return x ** 2


  def sing(self):
    print("Can sing")


class Mother:
  def __init__(self, hair_color='blonde'):
    self.hair_color = hair_color


  def dance(self):
    print("Can dance")


class Child(Father, Mother):
  def __init__(self, name, age, pension, eye_color=None, hair_color=None):
    Father.__init__(self, pension, eye_color) if eye_color is not None else Father.__init__(self, pension)
    Mother.__init__(self, hair_color) if hair_color is not None else Mother.__init__(self)
    
    self.name = name
    self.age = age


  def talk(self):
    print(f"Hi, my name is {self.name} and I am {self.age} years old")


# ===============
c1 = Child("John", 24, 1500, "green", "black")
print(c1.eye_color)
print(c1.hair_color)
print(c1.represent(5))

# GrandFather-ის represent() მეთოდის გამოძახება c1 ობიექტიდან
GrandFather.represent(c1)
super(Father, c1).represent()

print()

print(Child.mro(), "\n")
print(Child.__mro__, "\n")

print(c1.pension)