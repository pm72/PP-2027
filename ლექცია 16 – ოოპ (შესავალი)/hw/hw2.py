class User:
  status = 'Active'


  def __init__(self, user_name, email, age):
    self.user_name = user_name
    self.email = email
    self.age = age


  def get_info(self):
    if self.status == 'Active':
      print(f"\n{'=' * 40}\n")
      print(f"User: {self.user_name}")
      print(f"Email: {self.email}")
      print(f"Age: {self.age}")
      print(f"Status: {self.status}")


# ==================
users_data = [
  {
    'id': 1,
    'user_name': 'linda55',
    'email': 'lindagio84@gmail.com',
    'age': 34,
    'description': '',
  },
  {
    'id': 17,
    'user_name': 'sulamita',
    'email': 'sula117@gmail.com',
    'age': 31,
    'description': '',
  },
  {
    'id': 29,
    'user_name': 'henry',
    'email': 'henriko@hotmail.com',
    'age': 45,
    'description': '',
  },
  {
    'id': 113,
    'user_name': 'tomazino',
    'email': 'toma_zino@yahoo.com',
    'age': 22,
    'description': '',
  },
]

users = []

for user in users_data:
  u = User(user['user_name'], user['email'], user['age'])

  if u.age > 40:
    u.status = "Inactive"

  users.append(u)


for user in users:
  user.get_info()







'''

1. Create a class named 'User'.

2. The class should have a class attribute : 'status = "Active"" (assigned automatically to all new users).

3. Using the ' __ init __ method, accept and store individual object attributes: username', 'email", and 'age'.

4. Add a method 'get_info(self)" that prints the user's complete information in a formatted way.

5. Create two different user objects, call the 'get_info0)' method for them, and check their 'status' class attribute.

'''