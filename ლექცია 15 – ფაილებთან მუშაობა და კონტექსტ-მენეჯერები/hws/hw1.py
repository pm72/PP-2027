import os


def write_file(filename, author, quote):
  with open(fileneme, mode='w', encoding='utf-8') as file:
    file.write(f"{author}: {quote}\n")
    # file.writelines((author, ": ", quote, "\n"))


# ====================
folder = "files"
filename = "task1.txt"

os.makedirs(folder, exist_ok=True)
fileneme = os.path.join(folder, filename)

author = input("Enter the author: ")
quote = input("Entae the quote: ")

write_file(fileneme, author, quote)