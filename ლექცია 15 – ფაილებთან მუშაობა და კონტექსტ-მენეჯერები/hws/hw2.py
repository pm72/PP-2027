import os, csv


def get_survived(filename: str):
  with open(filename, mode='r', encoding='utf-8') as file:
    data = csv.DictReader(file)
    # survived = []

    # for row in data:
    #   if int(row['Survived']) == 1:
    #     survived.append(row)

    # return survived

    return [row for row in data if int(row['Survived']) == 1]


def write_survived(filename: str, data: list):
  with open(filename, mode='w', encoding='utf-8', newline='') as file:
    writer = csv.DictWriter(file, fieldnames=data[0].keys())

    writer.writeheader()
    writer.writerows(data)


# ====================
folder = "files"
filename = "titanic.csv"

os.makedirs(folder, exist_ok=True)
filename = os.path.join(folder, filename)
result = get_survived(filename)

filename = os.path.join(folder, "survived.csv")
write_survived(filename, result)
