from random import randint
n = randint(4, 10)
arr = [randint(1, 10) for j in range(n)]
print(f"Массив:{arr}")
s = ''
for i in range(len(arr) - 1):
    if arr[i+1] > arr[i]:
        s += str(arr[i+1]) + ' '

print(s)