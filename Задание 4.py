text = input("Введите текст: ")
words = text.split()

long_words = []
medium_words = []
short_words = []

for word in words:
    clean_word = word.strip(".,-!?")  

    if len(clean_word) > 7:
        long_words.append(clean_word)
    elif 4 <= len(clean_word) <= 7:
        medium_words.append(clean_word)
    else:
        short_words.append(clean_word)

print("Слова длиной больше 7 символов:")
print(*long_words)

print("Слова длиной от 4 до 7 символов:")
print(*medium_words)

print("Остальные слова:")
print(*short_words)