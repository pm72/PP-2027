def test():
  x = 1
  y = 2
  z = "test"


  def test2():
    nonlocal x, y, z

    x += 1

  
  return test2


def func_as_object(a, b):
  def add():
    return a + b

  
  def sub():
    return a - b

  
  def mul():
    return a * b

  
  def div():
    return a / b


  func_as_object.add = add
  func_as_object.sub = sub
  func_as_object.mul = mul
  func_as_object.div = div

  return func_as_object


def func1():
  a, b, c = 1, "line", [1, 2, 3]


  def func2():
    nonlocal a, b

    c.append(4)
    a += 1
    b += " " + str(a)

    return a, b, c


  return func2



# ================
# a = test()
# a = func_as_object(1, 3)
a = func1()