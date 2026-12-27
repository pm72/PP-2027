# ოოპ პრიონციპები

# ენკაპსულაცია – Encapsulation

# # public ატრიბუტები

# class BankAccount:
#   def __init__(self, name):
#     self.name = name


# # ==================
# acc = BankAccount("John")
# print(acc.name)

# acc.name = "Ann"
# print(acc.name)





# protected ატრიბუტები

# class BankAccount:
#   def __init__(self, name, bank):
#     self.name = name
#     self._bank = bank


# # ==================
# acc = BankAccount("John", "Step")

# print(acc._bank)

# acc._bank = "Tbilisi"

# print(acc._bank)




# # private ატრიბუტები

# class BankAccount:
#   def __init__(self, name, bank, balance):
#     self.name = name
#     self._bank = bank
#     self.__balance = balance


# # ==================
# acc = BankAccount("John", "Step", 1_500)

# # print(acc.__balance)

# print(acc._BankAccount__balance)

# acc._BankAccount__balance = 2_150

# print(acc._BankAccount__balance)








# getter, setter

# class BankAccount:
#   def __init__(self, name, bank, balance):
#     self.name = name
#     self._bank = bank
#     self.__balance = balance


#   def get_balance(self):
#     return self.__balance


#   def set_balance(self, value):
#     self.__balance = value if value > 0 else 0



# # ==================
# acc = BankAccount("John", "Step", 1_500)

# print(acc.get_balance())

# acc.set_balance(-500)
# print(acc.get_balance())

# acc.set_balance(500)
# print(acc.get_balance())






# # თვისება – property

# class BankAccount:
#   def __init__(self, name, bank, balance):
#     self.name = name
#     self._bank = bank
#     self.__balance = balance


#   def get_balance(self):
#     return self.__balance


#   def set_balance(self, value):
#     self.__balance = value if value > 0 else 0


#   balance = property(get_balance, set_balance)


# # ==================
# acc = BankAccount("John", "Step", 1_500)
# print(acc.balance)

# acc.balance = 2500
# print(acc.balance)

# acc.balance = -100
# print(acc.balance)

# acc.set_balance(1500)
# print(acc.get_balance())







# # თვისება – property

# class BankAccount:
#   def __init__(self, name, bank, balance):
#     self.name = name
#     self._bank = bank
#     self.__balance = balance


#   @property
#   def balance(self):
#     return self.__balance


#   @balance.setter
#   def balance(self, value):
#     self.__balance = value if value > 0 else 0


# # ==================
# acc = BankAccount("John", "Step", 1_500)
# print(acc.balance)

# acc.balance = 2500
# print(acc.balance)

# acc.balance = -100
# print(acc.balance)







# თვისება – property

# deleter

# class BankAccount:
#   def __init__(self, name, bank, balance):
#     self.name = name
#     self._bank = bank
#     self.__balance = balance


#   @property
#   def balance(self):
#     return self.__balance


#   @balance.setter
#   def balance(self, value):
#     self.__balance = value if value > 0 else 0


#   @balance.deleter
#   def balance(self):
#     del self.__balance


# # ==================
# acc = BankAccount("John", "Step", 1_500)
# print(acc.balance)

# acc.balance = 2500
# print(acc.balance)

# acc.balance = -100
# print(acc.balance)

# del acc.balance
# print(acc.balance)






# მემკვიდრეობითობა
# სტანდარტული მემკვიდრეობითობა

# class Animal:
#   def __init__(self, name, age):
#     self.name = name
#     self.age = age


#   def eat(self):
#     print(f"{self.name} is eating")


#   def sleep(self):
#     print(f"{self.name} is sleeping")


#   def run(self):
#     print(f"{self.name} is running")


#   def __str__(self):
#       return f"{self.name} is {self.age} years old."


# class Dog(Animal):
#   def __init__(self, name, age, color):
#     super().__init__(name, age)

#     self.color = color


#   def bark(self):
#     print(f"{self.name} is barking")


# class Cat(Animal):
#   # def __init__(self, eye_color):
#   #   self.eye_color = eye_color


#   def __init__(self, name, age, eye_color):
#     super().__init__(name, age)

#     self.eye_color = eye_color


#   def meow(self):
#     print(f"{self.name} is meowing")


# # ===================
# # dog1 = Dog("Max", 2, "Black")

# # print(dog1)

# # dog1.eat()
# # dog1.sleep()
# # dog1.run()
# # dog1.bark()
# # print(dog1.name)
# # print(dog1.age)
# # print(dog1.color)


# # cat1 = Cat("Green")
# # print(cat1)

# cat1 = Cat("Tom", 1, "Brown")

# print(cat1)

# cat1.eat()
# cat1.sleep()
# cat1.run()
# cat1.meow()
# print(cat1.name)
# print(cat1.age)
# print(cat1.eye_color)

# # Cat კლასს ქვემოთმოცემული ატრიბუტები და მეთოდები არ აქვს
# # cat1.bark()
# # print(cat1.color)





# შექვქმნათ `Dog` კლასის მემკვიდრე კლასი `GoldenRetriver`.
# გვაქვს ასეთი სტრუქტურა:

'''
class Animal
  class Dog
    class GoldenRetriver
  
  class Cat
'''

# class Animal:
#   def __init__(self, name, age):
#     self.name = name
#     self.age = age


#   def eat(self):
#     print(f"{self.name} is eating")


#   def sleep(self):
#     print(f"{self.name} is sleeping")


#   def run(self):
#     print(f"{self.name} is running")


#   def __str__(self):
#       return f"{self.name} is {self.age} years old."


# class Dog(Animal):
#   def __init__(self, name, age, color):
#     super().__init__(name, age)

#     self.color = color


#   def bark(self):
#     print(f"{self.name} is barking")


# class GoldenRetriever(Dog):
#   # def __init__(self, name, age, color):
#   #   super().__init__(name, age, color)


#   def play(self):
#     print(f"{self.name} is playing")


# class Cat(Animal):
#   # def __init__(self, eye_color):
#   #   self.eye_color = eye_color


#   def __init__(self, name, age, eye_color):
#     super().__init__(name, age)

#     self.eye_color = eye_color


#   def meow(self):
#     print(f"{self.name} is meowing")


# # ===================
# gr1 = GoldenRetriever("Spike", 2, "Black")

# print(gr1)
# gr1.eat()
# gr1.sleep()
# gr1.run()
# gr1.bark()
# print(gr1.name)
# print(gr1.color)







# # პოლიმორფიზმი

# class Shape:
#   def area(self):
#     raise NotImplementedError("area method is not implemented")


#   def perimeter(self):
#     raise NotImplementedError("perimeter method is not implemented")


# class circle(Shape):
#   def __init__(self, radius):
#     self.radius = radius


#   def area(self):
#     return (3.14 * self.radius ** 2)


#   def perimeter(self):
#     return 2 * 3.14 * self.radius


# class Rectangle(Shape):
#   def __init__(self, width, height):
#     self.width = width
#     self.height = height


#   def area(self):
#     return self.width * self.height


#   def perimeter(self):
#     return 2 * (self.width + self.height)  


# # ================
# c1 = circle(10)
# print(c1.area())
# print(c1.perimeter())

# r1 = Rectangle(10, 20)
# print(r1.area())
# print(r1.perimeter())





# # კლასის მეთოდები და სტატიკური მეთოდები / Class Methods & Static Methods

# class Computer:
#   __counter = 0


#   def __init__(self) -> None:
#     self. __price = 1_000

#     Computer.__counter += 1


#   @property
#   def price(self):
#     return self.__price


#   @price.setter
#   def price(self, new_price):
#     self.__price = new_price if type(new_price) in (int, float) and new_price > 0 else self.__price


#   def show(self):
#     print(f"Selling Price: ₾ {self.price}")


#   @classmethod
#   def get_counter(cls):
#     return cls.__counter


#   @staticmethod
#   def get_static_counter():
#     return Computer.__counter


# # ===============
# comp1 = Computer()
# comp1.show()

# comp1.price = 900
# comp1.show()

# print()

# for _ in range(10):
#   Computer()

# # classmethod
# print(f"Number of computers counted by the object: {comp1.get_counter()}")
# print(f"Number of computers counted by the class: {Computer.get_counter()}\n")

# # staticmethod
# print(f"Number of computers counted by the object: {comp1.get_static_counter()}")
# print(f"Number of computers counted by the class: {Computer.get_static_counter()}")





# განხილულ მაგალითში classmethod-სა და staticmethod-ს შორის განსხვავება არ ჩანს.

# კლასმეთოდები გამოიყენება ალტერნატიული __init__() მეთოდის შესაქმნელად. ერთზე მეტი __init__() მეთოდი (კონსტრუქტორი) რომ გვქონდეს.

class User:
  user_count = 0


  def __init__(self, name):
    self.name = name

    User.user_count += 1
    

  @classmethod
  def from_string(cls, first_name: str, last_name: str, age: int):
    '''ალტერნატიული კონსტრუქტორი'''

    return cls(f"{first_name.upper()} {last_name.upper()} is {age} years old")


  @staticmethod
  def is_valid_name(name: str):
    '''დამხმარე მეთოდი'''

    import regex

    return bool(regex.fullmatch(r"[A-Za-z\s]+", name))


# =================
user1 = User("magda berikashvili")
print(user1.name)
print(user1.user_count)
print(User.user_count, "\n")

user2 = User.from_string("giorgi", "tsulaia", 21)
print(user2.name)
print(user2.user_count)
print(User.user_count, "\n")

# სტატიკური მეთოდის გამოძახება
print(User.is_valid_name("Demetre Mamporia"))
print(User.is_valid_name(""))
print(User.is_valid_name("ეკატერინე დალაქიშვილი"))