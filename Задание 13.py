def extra_enumerate(x):
    total = sum(x)
    cum = 0
    
    for i, elem in enumerate(x):
        cum += elem
        frac = cum / total
        yield i, elem, cum, frac


# ввод с клавиатуры
x = list(map(int, input("Введите числа через пробел: ").split()))

for i, elem, cum, frac in extra_enumerate(x):
    print(i, elem, cum, round(frac, 2))