# ----Робота із списками----
my_list = [1, 2, 3, 4, 5]
my_list.append(10)
my_list.append(20)
my_list.remove(10)
print(f"Список після операцій: {my_list}")

# ----Знаходження суми----
numbers_list = [10, 20, 30, 40, 50]
sum_result = sum(numbers_list)
print(f"Сума чисел {numbers_list} = {sum_result}")

# ----Подвійні значення
original_list = [1, 2, 3, 4, 5]
doubled_list = [x * 2 for x in original_list]
print(f"Подвоєний список: {doubled_list}")

# ----Кортежі----

# 1. Робота із кортежами
fruits = ("яблуко", "банан", "апельсин")
print("Елементи кортежу:")
for fruit in fruits:
    print(fruit)

# 2. Об'єднання кортежів
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
combined_tuple = tuple1 + tuple2
print(f"Об'єднаний кортеж: {combined_tuple}")

# ----Словники----

# 1. Робота із словниками
athlete = {
    "ім'я": "Андрій Шевченко",
    "вік": 47,
    "спорт": "футбол",
    "команда": "Динамо Київ"
}
print("Інформація про спортсмена:")
for key, value in athlete.items():
    print(f"{key}: {value}")

# 2. Оновлення словника
books = {
    "1984": 1949,
    "Гаррі Поттер": 1997,
    "Мастер и Маргарита": 1967
}
books["Війна і мир"] = 1869
print("Оновлений словник книг:")
for book, year in books.items():
    print(f"{book}: {year}")

# 3. Пошук значення
countries = {
    "Україна": "Київ",
    "Польща": "Варшава",
    "Німеччина": "Берлін",
    "Франція": "Париж"
}
country = "Україна"
if country in countries:
    print(f"Столиця {country}: {countries[country]}")
else:
    print(f"Країна {country} не знайдена в словнику")