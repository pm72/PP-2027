# შევამოწმოთ ელ-ფოსტის ვალიდურობა:
#   * თუ ვალიდურია, დავბეჭდოთ რომ მომხმარებელი რაღაც სახელითა და ელ-ფოსტით წარმატებით შეინახა სისტემამ
#   * წინააღმდეგ შემთვევაში დაიბეჭდოს, რომ ელ-ფოსტა არ არის ვალიდური

# from time import sleep

# def check_email(func):
#   def wrapper(*args, **kwargs):
#     print("Checking email...")
#     sleep(1)

#     if '@' not in kwargs['email']:
#       print("Email not valid")

#       return

#     print("OK!")

#     return func(*args, **kwargs)

#   return wrapper


# # @check_email
# def my_test(username='', email=''):
#   print(f"User with username: '{username}' and email: '{email}' was saved success!")



# # ====================
# user = {
#   'username': 'linda55',
#   'email': 'test@gmail.com'
# }

# # my_test(user)       # KeyError: 'email'
# my_test(**user)     # my_test(username='pm72', email='test@gmail.com')








# ჩვენი დეკორატორი მშვენივრად მუშაობს.

# ერთი შესორება გავაკეთოთ დეკორატორში:
# if '@' not in kwargs['email']:

# მაგივრად ჩავწეროთ:

# if '@' not in kwargs.get('email', ''):

# ახლა თუ email საერთოდ არ გადაეცა ან არ შეიცავს '@', პროგრამა არ ჩავარდება, უბრალოდ დაბეჭდავს "Email not valid".

# from time import sleep

# def check_email(func):
#   def wrapper(*args, **kwargs):
#     print("Checking email...")
#     sleep(1)

#     if '@' not in kwargs.get('email', ''):
#       print("Email not valid")

#       return

#     print("OK!")

#     return func(*args, **kwargs)

#   return wrapper


# @check_email
# def my_test(username='', email=''):
#   print(f"User with username: '{username}' and email: '{email}' was saved success!")



# # ====================
# user = {
#   'username': 'linda55',
#   'email': 'test@gmail.com'
# }

# # my_test(user)
# my_test(**user)     # my_test(username='pm72', email='test@gmail.com')






# უფრო რეალური მაგალითი.
#   * შევამოწმოთ მომხმარებლის სახელი და პაროლი.
#   * თუ ორივე დაემთხვა დაბეჭდოს ნაყიდი საქონლის დეტალები (დასახელება, ფასი)

# ჯერ მხოლოდ ნაყიდი პროდუქტ(ებ)ისა და ბეჭდვის ფუნქციები დავწეროთ

# def view_products(products: list):
#   print("\nShop details:\n")
#   print("=" * 30)
#   print(f"  {'Purshased item':<20}{'Price'}")
#   print("=" * 30)

#   for product in products[:-1]:
#     print(f"  {product.get('name'):<20}{product.get('price'):<.2f}")
#     print("-" * 30)
  
#   print(f"\n  Total price: {products[-1]['total_price']:.2f}\n")


# def my_shop():
#   products = [
#     {'name': 'Ball', 'price': 120},
#     {'name': 'Short', 'price': 155},
#     {'name': 'T-shirt', 'price': 135},
#     {'name': 'Cap', 'price': 72},
#   ]

#   products.append(
#     {
#       'total_price': sum([product.get('price', 0) for product in products])
#     }
#   )

#   view_products(products)


# # =====================
# my_shop()




# შევქმნათ მომხმარებელი და my_shop(**user) ფუნაქციას გადავცეთ არგუმენტად,
# ხოლო my_shop() ფუნქციას ჩავუწეროთ *args და `**kwargs პარამეტრები.
# ეს პარამტრები დაგვჭირდება დეკორატორის დაწერისას.
# გავუშვათ პროგრამა... არაფერი შეცვლილა.

# def view_products(products: list):
#   print("\nShop details:\n")
#   print("=" * 30)
#   print(f"  {'Purshased item':<20}{'Price'}")
#   print("=" * 30)

#   for product in products[:-1]:
#     print(f"  {product.get('name'):<20}{product.get('price'):<.2f}")
#     print("-" * 30)
  
#   print(f"\n  Total price: {products[-1]['total_price']:.2f}\n")


# def my_shop(*args, **kwargs):
#   products = [
#     {'name': 'Ball', 'price': 120},
#     {'name': 'Short', 'price': 155},
#     {'name': 'T-shirt', 'price': 135},
#     {'name': 'Cap', 'price': 72},
#   ]

#   products.append(
#     {
#       'total_price': sum([product.get('price', 0) for product in products])
#     }
#   )

#   view_products(products)


# # =====================
# user = {
#   'username': input("Username: ").strip().lower(),
#   'password': input("password: ").strip().lower(),
# }

# my_shop(**user)





# ახლა მომხმარებლის შესამოწმებელი დეკორატორი დავწეროთ.
# ვამოწმებთ მომხმარებლის სახელსა და პაროლს და დამთხვევის შემთვევაში ვბეჭდავთ ჩეკ-ლისტს.
# გამოდის, რომ ეს ლისტი ეკუთვნის რომელიღაც დარეგისტრირებულ მომხმარებელს.

# from time import sleep

# def check_user(func):
#   def wrapper(*args, **kwargs):
#     print("\nChecking user...")
#     sleep(1)

#     # if kwargs.get('username') == 'linda55' and kwargs.get('password') == 'step2026':
#     if all((kwargs.get('username') == 'linda55', kwargs.get('password') == 'step2026')):
#       print("OK!\n")
#       sleep(1)
#       print(f"Welcome {kwargs.get('username')} to our online shop!\n")

#       # return func()   # შეიძლება ასეც
#       return func(*args, **kwargs)

#     print("Wrong...\n")
#     print("Username or password do not match!\n")
  
  
#   return wrapper


# def view_products(products: list):
#   print("\nShop details:\n")
#   print("=" * 30)
#   print(f"  {'Purshased item':<20}{'Price'}")
#   print("=" * 30)

#   for product in products[:-1]:
#     print(f"  {product.get('name'):<20}{product.get('price'):<.2f}")
#     print("-" * 30)
  
#   print(f"\n  Total price: {products[-1]['total_price']:.2f}\n")


# @check_user
# def my_shop(*args, **kwargs):
#   products = [
#     {'name': 'Ball', 'price': 120},
#     {'name': 'Short', 'price': 155},
#     {'name': 'T-shirt', 'price': 135},
#     {'name': 'Cap', 'price': 72},
#   ]

#   products.append(
#     {
#       'total_price': sum([product.get('price', 0) for product in products])
#     }
#   )

#   view_products(products)



# # =====================
# user = {
#   'username': input("Username: ").strip().lower(),
#   'password': input("password: ").strip().lower(),
# }

# my_shop(**user)






# ფუნქციას შესაძლებელია ჰქონდეს ერთზე მეტი დეკორატორი

# def add_nums(a, b):
#   return a + b


# # ===============
# print(add_nums(3, 5))





# შევქმნათ დეკორატორი document_it და დავადოთ ჩვენს add_nums ფუნქციას.

# def document_it(func):
#   def wrapper(*args, **kwargs):
#     print("Running function:", func.__name__)
#     print("Positional arguments:", args)
#     print("Keyword arguments:", kwargs)

#     result = func(*args, **kwargs)

#     print("Result:", result)

#     return result
  
#   return wrapper


# @document_it
# def add_nums(a, b):
#   return a + b


# # ===============
# print(add_nums(3, 5))






# დავწეროთ კიდევ ერთი დეკორატორი და add_nums ფუნქციას დავადოთ.

# def document_it(func):
#   def wrapper(*args, **kwargs):
#     print("Running function:", func.__name__)
#     print("positional argumnets:", args)
#     print("Keword argumnets:", kwargs)

#     result = func(*args, **kwargs)

#     print("Result:", result)

#     return result
  
#   return wrapper


# def squre_it(func):
#   def new_wrapper(*args, **kwargs):
#     print("Running function:", func.__name__)
    
#     result = func(*args, **kwargs)

#     return result ** 2
  
#   return new_wrapper


# # @document_it
# @squre_it
# def add_nums(a, b):
#   return a + b


# # ===============
# print(add_nums(3, 5))






# ახლა ორივე დეკორატორი დავადოთ add_nums ფუნქციას.
# გვაქვს ე.წ. დეკორატორების პრიორიტეტი.
# პირველად შესრულდება ის რომელიც პირველი ადევს ფუნქციას, შემდეგ მეორე და ა.შ.

# def document_it(func):
#   def wrapper(*args, **kwargs):
#     print("Running function:", func.__name__)
#     print("positional argumnets:", args)
#     print("Keword argumnets:", kwargs)

#     result = func(*args, **kwargs)

#     print("Result:", result)

#     return result
  
#   return wrapper


# def squre_it(func):
#   def new_wrapper(*args, **kwargs):
#     print("Running function:", func.__name__)
    
#     result = func(*args, **kwargs)

#     return result ** 2
  
#   return new_wrapper


# @document_it
# @squre_it
# def add_nums(a, b):
#   return a + b


# # ===============
# print(add_nums(3, 5))





# შევცვალოთ დეკორატორების ფუნქციაზე დადების თანმიმდევრობა

def document_it(func):
  def wrapper(*args, **kwargs):
    print("Running function:", func.__name__)
    print("positional argumnets:", args)
    print("Keword argumnets:", kwargs)

    result = func(*args, **kwargs)

    print("Result:", result)

    return result
  
  return wrapper


def squre_it(func):
  def new_wrapper(*args, **kwargs):
    print("Running function:", func.__name__)
    
    result = func(*args, **kwargs)

    return result ** 2
  
  return new_wrapper


@squre_it
@document_it
def add_nums(a, b):
  return a + b


# ===============
print(add_nums(3, 5))