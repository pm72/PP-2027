#1 გამოძახებების მთვლელი

# def make_counter(start_value=0):
#   def inner():
#     nonlocal start_value

#     start_value += 1

#     return start_value

#   return inner


# # ===============
# counter = make_counter(10)

# print(counter())
# print(counter())
# print(counter())
# print(counter())





#2: დროისა და მეტამონაცემების დეკორატორი / Execution Time $ Metadata Logger Decorator

# from functools import wraps
# from time import time

# def log_execution(func):
#   @wraps(func)
#   def wrapper(*args, **kwargs):
#     start_time = time()
#     result = func(*args, **kwargs)
#     end_time = time()

#     execution_time = end_time - start_time

#     print(f"Running {func.__name__}... Executes in {execution_time: .4f} seconds")

#     return result

#   return wrapper


# @log_execution
# def do_something(a, b):
#   '''
#   The function calculates the sum of the numbers that leave a remainder of 2 when divided by 3 within the range [a, b].
#   '''

#   if a > b:
#     a, b = b, a
  
#   return sum([i for i in range(a, b) if i % 3 == 2])
    

# # ==================
# print(do_something(18, 10 ** 7), "\n")
# print(do_something.__name__)
# print(do_something.__doc__)





#3 წვდომის შეზღუდვის დეკორატორი / Password Required Decorator

def require_role(allowed_role:str='admin'):
  def decorator(func):
    def wrapper(*args, **kwargs):
      if kwargs.get('user_role') == allowed_role:
        return func(*args, **kwargs)
      
      return "Permission Denied: User is not an admin"

    return wrapper

  return decorator


@require_role()
def user(user_role:str, password:str):
  if user_role == 'admin' and password == 'Step2026':
    return "You entered as admin"
 
  return "Fail"


# =====================
print(user(user_role="admin", password='Step2026'), "\n")
print(user(user_role="sulamita", password='Step2026'), "\n")
print(user(user_role="admin", password='step2026'), "\n")
print(user('admin', 'Step2026'))
