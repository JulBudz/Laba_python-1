try:
    s = input("Введите число: ")

   
    s = s.replace(',', '.')
    num = float(s)

    if num < 0:
        raise ValueError

    rub = int(num)  
    kop = int(round((num - rub) * 100))  

    print(f"{rub} руб. {kop:02d} коп.")

except:
    print("Некорректный формат!")