def even_numbers():
  step = 0

  while True:
    yield step

    step += 2


# ===============
i = 1

for item in even_numbers():
  if i > 10:
    break

  print(item)

  i += 1


# func = even_numbers()

# print(next(func))
# print(next(func))