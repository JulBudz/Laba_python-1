import random

n = random.randint(1, 100)
print("n =", n)

arr = [random.randint(1, 100) for _ in range(n)]

size = 1
while size < n:
    size *= 2

zeros_to_add = size - n
arr += [0] * zeros_to_add

print("Массив:", arr)
print("Размер массива:", len(arr))