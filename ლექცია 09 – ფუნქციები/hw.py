def create_user_profile(first_name, last_name, role="student", is_active=True):
  return {
    'first_name': first_name,
    'last_name': last_name,
    'role': role,
    'is_active': is_active
  }


def add_task1(task_name, task_list=[]):
  # ფუნქციას პარამეტრი task_list წარმოადგენს სიას – `referens`-ს.
  # ფუნქციის ყოველი გამოძახებისას სიას დაემატება ახალი დავალება
  # საბოლოოდ დაბრუნდება დავალებების სია.

  task_list.append(task_name)

  return task_list


def add_task2(task_name, task_list=None):
  # ფუნქციას პარამეტრი არის None ობიექტი
  # მისი გამოძახებისას rask_list პარამეტრი მუდმივად იქმნება None
  # სიას დაემატება მხოლოდ ერთი დავალება
  # სამჯერ გამოძახებისას სამივეჯერ მივიღებთ ერთ ელემენტიან სიას, სადაც ლემენტი იქნება კონკრეტული დავალება.

  if task_list is None:
    task_list = []

  task_list.append(task_name)

  return task_list


def analyze_text(text, min_length=3, ignore_stopwords=None):
  if ignore_stopwords is None:
    ignore_stopwords = []

  words = text.split()
  count = 0

  for word in words:
    if len(word) >= min_length and word not in ignore_stopwords:
      count += 1

  return count



# =================
# print(create_user_profile("Lana" , "Buchukuri"))
# print(create_user_profile("Tornike" , "Todua"))
# print(create_user_profile("Manana" , "Losaberidze", role='Lecturer'))


print(add_task1('Get Milk'))
print(add_task1('Buy Mobile'))
print(add_task1('Pay Internet'), "\n")

print(add_task2('Get Auto'))
print(add_task2('Rake Leaves'))
print(add_task2('Finish Video'))


# result = analyze_text("Hello Ana, how are you?")
# result = analyze_text("Hello Ana, how are you?", ignore_stopwords=['Hello'])

# print(result)