# ჩადგმული ფუნქციები – Nested Functions

# def outer():
#   print("Outer Function")


#   def inner():
#     print("Inner Function")



# # =============
# outer()





# def outer():
#   print("Outer Function")


#   def inner():
#     print("Inner Function")


#   inner()



# # =============
# outer()







# def outer():
#   print("Outer Function")


#   def inner():
#     return "Inner Function"


#   inner()



# # =============
# outer()

# print(outer())







# def outer():
#   print("Outer Function")


#   def inner():
#     return "Inner Function"


#   return inner()



# # =============
# print(outer())






# LEGB – Local, Enclosing, Global, Built-in

# def outer():
#   print("Outer Function")


#   def inner():
#     print("Inner Function")


#   inner()



# # =============
# x = "Global Variable"

# outer()

# print(x)





# ახლა იგივე ცვლადი შექვმნათ ორივე ფუნქციაში.

# def outer():
#   x = "Enclosing Variable"
#   print(x)
  
#   # print("Outer Function")


#   def inner():
#     x = 'Local Variable'
#     print(x)

#     # print("Inner Function")


#   inner()



# # =============
# x = "Global Variable"

# outer()

# print(x)






# inner() ფუნქციაში დავაკომენტაროთ x = "Local Variable"

# def outer():
#   # x = "Enclosing Variable"
#   print(x)
  
#   # print("Outer Function")


#   def inner():
#     # x = 'Local Variable'
#     print(x)

#     # print("Inner Function")


#   inner()



# # =============
# x = "Global Variable"

# outer()

# print(x)



# nonlocal

# def outer():
#   x = 'Enclosing Varible'
#   print(x)
  

#   def inner():
#     # x += 'Hello'    # UnboundLocalError: cannot access local variable 'x' where it is not associated with a value

#     # nonlocal x
#     global x
#     x += ' Hello'

#     print(x)
    

#   inner()



# # =============
# x = "Global Variable"

# outer()

# print(x)






# closure – ჩაკეტვა

# სტანდარტული ფუნქციის გამოძახების მაგალითი

# def counter():
#   count = 0

#   print("conter function")

#   count += 1

#   return count


# # ================
# print(counter())
# print(counter())
# print(counter())

# # print(count)    # NameError: name 'count' is not defined. Did you mean: 'counter'?




# გამოვიყენოთ ჩაკეტვა – Closure

def make_counter():
  count = 0


  def counter():
    nonlocal count

    count += 1

    return count


  return counter



# ================
counter1 = make_counter()

print(counter1)
print(counter1())
print(counter1())
print(counter1())