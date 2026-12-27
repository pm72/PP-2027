class SmartDevice:
  def __init__(self, brand: str):
    self.brand = brand
    self.__is_on = False


  @property
  def brand(self):
    return self.__brand


  @brand.setter
  def brand(self, value: str):
    self.__brand = value


  @property
  def is_on(self):
    return self.__is_on


  @is_on.setter
  def is_on(self, value):
    self.__is_on = value if type(value) in (bool,) else self.__is_on


  def turn_on(self):
    if not self.is_on:
      self.is_on = True
  
  
  def turn_off(self):
    if self.is_on:
      self.is_on = False


class SmartLight(SmartDevice):
  def __init__(self, brand: str, britness=0):
    super().__init__(brand)

    self.britness = britness


  @property
  def britness(self):
    return self.__britness


  @britness.setter
  def britness(self, value):
    self.__britness = value if type(value) in (int,) else self.__britness


  def turn_on(self):
    super().turn_on()

    print("Status:", self.is_on)
    print("BrandL:", self.brand)
    print("Britness:", self.britness, "\n")

    return 


  def turn_off(self):
    super().turn_off()
    self.britness = 0

    print("Status:", self.is_on)
    print("BrandL:", self.brand)
    print("Britness:", self.britness, "\n")

    return 


# ================
sl1 = SmartLight("Intel", 56)
sl1.turn_on()
sl1.turn_off()