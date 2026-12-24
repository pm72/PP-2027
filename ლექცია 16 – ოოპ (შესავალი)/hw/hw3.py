class Product:
  shop_name = "MegaShop"


  def __init__(self, name, price, stock):
    self.name = name
    self.price = price
    self.stock = stock


  def sell(self, quantity):
    if self.stock >= quantity:
      self.stock -= quantity

      print(f"Sold {quantity} {self.name}, remaining: {self.stock}")


# ==================
products_data = [
  {
    'name': 'Cofee',
    'price': 15.67,
    'stock': 15,
    'ship_by': 'PM_company'
  },
  {
    'name': 'Tea',
    'price': 10.05,
    'stock': 23,
    'ship_by': 'PM_company'
  },
  {
    'name': 'Chicken',
    'price': 24.32,
    'stock': 132,
    'ship_by': 'Lora_company'
  },
  {
    'name': 'Piglet',
    'price': 135.21,
    'stock': 52,
    'ship_by': 'Lora_company'
  },
  {
    'name': 'Sulguni Chees',
    'price': 21.89,
    'stock': 71,
    'ship_by': 'Lora_company'
  },
]

products = []

for product in products_data:
  products.append(Product(
    product['name'],
    product['price'],
    product['stock']
  ))

for product in products:
  if product.name == 'Cofee':
    product.sell(20)
  elif product.name == 'Tea':
    product.sell(12)
  elif product.name == 'Chicken':
    product.sell(114)





'''

– Create a class named "Product'.

– Add a class attribute 'shop_name = "MegaShop" (all products belong to the same store).

– In the '__init __' method, accept and store object attributes: 'name', 'price', and 'stock'.

– Add a method 'sell(self, quantity)" that reduces the 'stock' by the given quantity and prints an appropriate message (e.g., – "Sold 2 laptops, remaining: 8").

– Create a product object, call the 'sell' method, and observe how the object's attribute updates.

'''