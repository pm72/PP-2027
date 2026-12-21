import os, csv


def get_companies(filename: str):
  with open(filename, mode='r', encoding='utf-8') as file:
    data = csv.DictReader(file)
    # survived = []

    # for row in data:
    #   if int(row['Number of employees']) > 1_000:
    #     survived.append(row)

    # return survived

    return [row for row in data if int(row['Number of employees']) > 1_000]


def write_survived(filename: str, data: list):
  # with open(filename, mode='w', encoding='utf-8', newline='') as file:
  #   writer = csv.DictWriter(file, fieldnames=('Name', 'Industry', 'Number of employees'))

  #   # new_data = []

  #   # for row in data:
  #   #   context = {
  #   #     'Name': row['Name'],
  #   #     'Industry': row['Industry'],
  #   #     'Number of employees': row['Number of employees'],
  #   #   }

  #   #   new_data.append (context)

  #   new_data = [
  #     {'Name': row['Name'],
  #     'Industry': row['Industry'],
  #     'Number of employees': row['Number of employees']}
  #     for row in data
  #   ]

  #   writer.writeheader()
  #   writer.writerows(new_data)

  with open(filename, mode='w', encoding='utf-8', newline='') as file:
      writer = csv.DictWriter(file, fieldnames=('Name', 'Industry', 'Number of employees'), extrasaction='ignore')

      writer.writeheader()
      writer.writerows(data)


# ====================
folder = "files"
filename = "ssl_companies.csv"

os.makedirs(folder, exist_ok=True)
filename = os.path.join(folder, filename)
result = get_companies(filename)

filename = os.path.join(folder, "sorted_comanies.csv")
write_survived(filename, result)
