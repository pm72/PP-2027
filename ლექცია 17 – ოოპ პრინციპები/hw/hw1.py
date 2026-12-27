class Employee:
  def __init__(self, name, salary):
    self.__name = name
    self.__salary = salary


  @property
  def name(self):
    return self.__name


  @property
  def salary(self):
    return self.__salary


  @salary.setter
  def salary(self, value):
    self.__salary = value if type(value) in (int, float) and value > 0 else 0


  @salary.deleter
  def salary(self):
    del self.__salary
  

class Manager(Employee):
  def __init__(self, name, salary, departament):
    super().__init__(name, salary)

    self.departament = departament


  def get_info(self):
    return f"{self.name}, {self.departament}, {self.salary}"


# ===============
manager1 = Manager("Jana", 1580, 'Java Developer')

# print(manager1.__salary)    # AttributeError: 'Manager' object has no attribute '__salary'. Did you mean: 'salary'?

print(manager1.get_info())