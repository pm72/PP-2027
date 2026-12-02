# Age Calculator

# try:
#   birth_year = int(input("Please enter your birth year: "))

#   age = 2026 - birth_year
# except ValueError:
#   print("Please enter only digits!")
# else:
#   print(f"You are {age} old.")



# Password Validator

try:
  password = input("Please enter password: ")

  if len(password) < 6:
    raise ValueError("Password is too short!")
except ValueError as e:
  print(e)
else:
  print("OK!")