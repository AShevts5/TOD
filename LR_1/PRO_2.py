summ_p = 0
summ_o = 0

for i in range(5):
    c = int(input("Введите число: "))
    if c == 0:
        break
    if c > 0:
        summ_p = summ_p + c
    else:
        summ_o = summ_o + c

print(f"Сумма положительных чисел = {summ_p}")
print(f"Сумма отрицательных чисел = {summ_o}")