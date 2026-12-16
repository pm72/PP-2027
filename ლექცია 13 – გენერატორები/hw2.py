words = ['python', 'generator', 'yield', 'code', 'ai', 'developer']

world_length_filter = (word.upper() for word in words if len(word) > 4)

for item in world_length_filter:
  print(item)