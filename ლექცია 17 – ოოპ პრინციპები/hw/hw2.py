# class Payment:
#   __balance = 0


#   def __init__(self, amount=0):
#     if type(amount) in (int, float) and amount > 0:
#       Payment.__balance += amount


#   @property
#   def balance(self):
#     return Payment.__balance


#   @balance.setter
#   def balance(self, value):
#     if type(value) in (int, float) and value >= 0:
#       Payment.__balance = value


#   def process_payment(self, amount):
#     print("Processing payment...")


# class CreditCardPaymant(Payment):
#   def process_payment(self, amount):
#     from time import sleep

#     super().process_payment(amount)
#     sleep(1)

#     if 0 < amount <= self.balance:
#       self.balance -= amount

#       return f"{amount} GEL paid by bank card"

#     return "Insufficient funds or invalid amount"


# class PayPalPaymant(Payment):
#   def process_payment(self, amount):
#     from time import sleep
    
#     super().process_payment(amount)
#     sleep(1)

#     if 0 < amount <= self.balance:
#       self.balance -= amount

#       return f"{amount} GEL paid via PayPal"

#     return "Insufficient funds or invalid amount"


# # ==============
# p1 = Payment(2500)

# card = CreditCardPaymant()
# print(card.process_payment(1000))
# print(f"Remaining balance: {p1.balance} GEL\n")

# paypal = PayPalPaymant()
# print(paypal.process_payment(500))
# print(f"Remaining balance: {p1.balance} GEL\n")


# # Paymant() კლასის ახალი ობიექტის შექმნისას თანხა დარჩენილს დაემატება
# p2 = Payment(5000)
# print(p2.balance)



# შევქმნათ რამდენიმე მომხმარებლის დამოუკიდებელი ანგარიშები.
# ამ შემთხვევაში უკეთესი იქნება საერთო ბალანსის ცალკე Account ობიექტში შენახვა, რომელსაც ორივე გადახდის მეთოდი გამოიყენებს.

# მთავარი განსხვავება იქნება ის, რომ ორივე შვილობილი კლასი ერთსა და იმავე Account ობიექტს გამოიყენებს.

# class Account:
#   def __init__(self, balance) -> None:
#     self.balance = balance


#   @property
#   def balance(self):
#     return self.__balance


#   @balance.setter
#   def balance(self, value):
#     if type(value) in (int, float) and value >= 0:
#       self.__balance = value
#     else:
#       raise ValueError("Invalid balance")


# class Payment:
#   def __init__(self, account: Account):
#     self.account = account


#   def process_payment(self, amount):
#     print("Processing payment...")


# class CreditCardPayment(Payment):
#   def process_payment(self, amount):
#     amount = abs(amount)

#     super().process_payment(amount)

#     if type(amount) in (int, float) and amount <= self.account.balance:
#       self.account.balance -= amount

#       return f"{amount} GEL paid by bank card"

#     return "Insufficient funds or invalid amount"


# class PayPalPayment(Payment):
#   def process_payment(self, amount):
#       amount = abs(amount)
      
#       super().process_payment(amount)
  
#       if type(amount) in (int, float) and amount <= self.account.balance:
#         self.account.balance -= amount
  
#         return f"{amount} GEL paid via PayPal"
  
#       return "Insufficient funds or invalid amount"


# # ==================
# account = Account(2500)

# card = CreditCardPayment(account)

# print("Your balance:", account.balance)
# print(card.process_payment(1000))
# print(f"Remaining balance: {account.balance} GEL\n")

# paypal = PayPalPayment(account)
# print(paypal.process_payment(-500))
# print(f"Remaining balance: {account.balance} GEL\n")

# account2 = Account(6000)
# print("Account2's balance:", account2.balance)






# ავიცილოთ თავიდან შვილობილ კლასებში კოდის დუბლირება

class Account:
  def __init__(self, balance) -> None:
    self.balance = balance


  @property
  def balance(self):
    return self.__balance


  @balance.setter
  def balance(self, value):
    if type(value) in (int, float) and value >= 0:
      self.__balance = value
    else:
      raise ValueError("Invalid balance")


class Payment:
  def __init__(self, account: Account):
    self.account = account


  def process_payment(self, amount):
    amount = abs(amount)

    print("Processing payment...")

    if type(amount) in (int, float) and amount <= self.account.balance:
      self.account.balance -= amount

      return amount

    return None


class CreditCardPayment(Payment):
  def process_payment(self, amount):
    result = super().process_payment(amount)

    if result is not None:
      return f"{result} GEL paid by bank card"

    return "Insufficient funds or invalid amount"


class PayPalPayment(Payment):
  def process_payment(self, amount):
      result = super().process_payment(amount)

      if result is not None:
        return f"{result} GEL paid via PyPal"

      return "Insufficient funds or invalid amount"


# ==================
account = Account(2500)

card = CreditCardPayment(account)

print("Your balance:", account.balance)
print(card.process_payment(1000))
print(f"Remaining balance: {account.balance} GEL\n")

paypal = PayPalPayment(account)
print(paypal.process_payment(-500))
print(f"Remaining balance: {account.balance} GEL\n")

account2 = Account(6000)
print("Account2's balance:", account2.balance)