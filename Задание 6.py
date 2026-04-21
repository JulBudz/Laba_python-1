text = input("Введите предложение: ")

for symbol in text:
    if text.count(symbol) == 1:
        print(symbol, end=" ")