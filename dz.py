
# a = 5
# b = 4

# S = (a * b)
# print(S)

# year = int(input("Введіть рік: "))

# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     print(year, "Є високосним")
# else:
#     print(year, "Не є вискосним")

# number = int(input("Введіть число для таблиці множення: "))

# for i in range(1, 11):
#     print(number, "x", i, "=", number * 1 )

# number = 1
# total = 0


# while number <= 50:
#     if number % 2 == 0:
#         number += 1

#     total += number
#     number += 1


# print(f"Сума непарних чисел від 1 до 50: {total}")

def create_full_name(first_name, last_name="Іванов"):
    full_name = last_name + " " + first_name
    return full_name


full_name1 = create_full_name(first_name="Петро", last_name="Петренко")
print(f"Повне ім'я: {full_name1}")

full_name2 = create_full_name(first_name="Олена")
print(f"Повне ім'я: {full_name2}")


