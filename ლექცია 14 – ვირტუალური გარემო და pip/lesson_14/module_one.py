# import module_two

# sum_numbers = module_two.add(5, 7)

# print(sum_numbers)



# from module_two import add

# sum_numbers = add(5, 7)

# print(sum_numbers)




# packgage

# from . module_two import add

# sum_numbers = add(5, 7)

# print(sum_numbers)





# import in __init__.py

# from . module_two import add
# from . import divide

# sum_numbers = add(5, 7)
# print(sum_numbers)

# div_numbers = divide(10, 5)
# print(div_numbers)





# import faker

# fake = faker.Faker()

# print(fake.first_name())
# print(fake.last_name())
# print(fake.address())





from faker import Faker

fake = Faker()

print(fake.first_name())
print(fake.last_name())
print(fake.address())




# ======================
print()