money = {
    5000: 10,
    1000: 10,
    500: 10,
    100: 20,
    50: 20,
    10: 50
}

amount = int(input("Введите сумму: "))

result = []
rest = amount

for note in sorted(money.keys(), reverse=True):
    count = min(rest // note, money[note])
    if count > 0:
        result.append(f"{count}*{note}")
        rest -= count * note

if rest != 0:
    print("Операция не может быть выполнена!")
else:
    print(" + ".join(result))