card = input("Введите номер карты (16 цифр): ")

if len(card) == 16 and card.isdigit():
    result = card[:4] + " **** **** " + card[-4:]
    print(result)
else:
    print("Некорректный номер карты!")