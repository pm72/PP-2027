# import module_two

# sum_numbers = module_two.add(5, 7)

# print(sum_numbers)





# from module_two import add

# sum_numbers = add(5, 7)

# print(sum_numbers)




# Relative Import

# from . module_two import add

# sum_numbers = add(5, 7)
# print(sum_numbers)


# from . import module_two

# sum_numbers = module_two.add(5, 7)
# print(sum_numbers)




from . module_two import add
from . import divide

sum_numbers = add(5, 7)
print(sum_numbers)

div_numbers = divide(10, 5)
print(div_numbers)