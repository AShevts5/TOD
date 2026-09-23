text = input("Введите текст телеграммы: ")
tariff = 5
s = text.split()  # список всех слов телеграммы
price = len(s) * tariff
print(f"Стоимость телеграммы: {price}")

