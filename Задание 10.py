password = input("Введите пароль: ")

has_lower = False
has_upper = False
has_digit = False
has_symbol = False

for ch in password:
    if ch.islower():
        has_lower = True
    elif ch.isupper():
        has_upper = True
    elif ch.isdigit():
        has_digit = True
    else:
        has_symbol = True

score = 0

if len(password) >= 8:
    score += 1
if has_lower:
    score += 1
if has_upper:
    score += 1
if has_digit:
    score += 1
if has_symbol:
    score += 1

if score <= 2:
    print("Слабый пароль")
elif score <= 4:
    print("Средний пароль")
else:
    print("Надежный пароль")