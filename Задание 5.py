text = input("Введите предложение: ")

words = text.replace(",", " ,").split()
result = []

for word in words:
    if word != "," and word[0].isupper():
        result.append(word.upper())
    else:
        result.append(word)

new_text = " ".join(result)
new_text = new_text.replace(" ,", ",")

print(new_text)