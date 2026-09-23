from random import randint

a = randint(1, 100)

while True:
    num = input("Угадайте число (от 1 до 100, или 'exit' для выхода): ")
    
    if num.lower() == "exit":
        print("Выход из игры")
        break
    
    if not num.isdigit():
        print("Введите число: ")
        continue
    
    user = int(num)
    
    if user == a:
        print("Угадал!")
        break
    elif user > a:
        print("Твоё число больше")
    else:
        print("Твоё число меньше")