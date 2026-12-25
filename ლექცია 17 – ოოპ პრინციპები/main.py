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

from typing import Any


class Animal:
  def __init__(self, name, age):
    self.name = name
    self.age = age


  def eat(self):
    print(f"{self.name} is eating")


  def sleep(self):
    print(f"{self.name} is sleeping")


  def run(self):
    print(f"{self.name} is running")


  def __str__(self):
      return f"{self.name} is {self.age} years old."


class Dog(Animal):
  def __init__(self, name, age, color):
    super().__init__(name, age)

    self.color = color


  def bark(self):
    print(f"{self.name} is barking")


class Cat(Animal):
  # def __init__(self, eye_color):
  #   self.eye_color = eye_color


  def __init__(self, name, age, eye_color):
    super().__init__(name, age)

    self.eye_color = eye_color


  def meow(self):
    print(f"{self.name} is meowing")


# ===================
# dog1 = Dog("Max", 2, "Black")

# print(dog1)

# dog1.eat()
# dog1.sleep()
# dog1.run()
# dog1.bark()
# print(dog1.name)
# print(dog1.age)
# print(dog1.color)


# cat1 = Cat("Green")
# print(cat1)

cat1 = Cat("Tom", 1, "Brown")

print(cat1)

cat1.eat()
cat1.sleep()
cat1.run()
cat1.meow()
print(cat1.name)
print(cat1.age)
print(cat1.eye_color)

# ატრიბუტები და მეთოდები არ აქვს
# cat1.bark()
# print(cat1.color)