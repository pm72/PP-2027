# def greeter_bot():
#   name = yield "Enter your name: "
  
#   while True:
#     if name is None:
#       return

#     name = yield f"Hello, {name}"


# # =================
# func = greeter_bot()

# try:
#   print(next(func))

#   print(func.send("Paata"))
#   print(func.send("Teona"))
#   print(func.send("Demetre"))
#   print(func.send("Alexandre"))
  
#   print(func.send(None))
# except StopIteration:
#   print("Generator Finished")



# ყოველი სახელის ბეჭდვამდე დავბეჭდოთ Enter your name:


def greeter_bot():
  while True:
    name = yield "Enter your name: "
    if name is None:
      return

    print("Hello,", name)


# =================
func = greeter_bot()

try:
  print(next(func))

  print(func.send("Paata"))
  print(func.send("Teona"))
  print(func.send("Demetre"))
  print(func.send("Alexandre"))
  
  print(func.send(None))
except StopIteration:
  print("Generator Finished")