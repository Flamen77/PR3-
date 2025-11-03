# Таблиця множення
number = 5
print(f"Таблиця множення для {number}:")
for i in range(1, 11):
    print(f"{number} × {i} = {number * i}")

# Сума чисел
numbers = [1, 2, 3, 4, 5]
total = 0
for num in numbers:
    total += num
print(f"Сума чисел {numbers} = {total}")

# Факторіал числа
n = 6
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print(f"Факторіал {n} = {factorial}")

# Парні числа
print("Парні числа від 1 до 50:")
for i in range(2, 51, 2):
    print(i, end=" ")
print()

# Пошук простих чисел
start = 1
end = 30
print(f"Прості числа від {start} до {end}:")
for num in range(start, end + 1):
    if num > 1:
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            print(num, end=" ")
print()