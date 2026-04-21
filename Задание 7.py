addresses = ["www.google", "yandex.ru", "www.youtube.com", "www.python"]

new_addresses = []

for address in addresses:
    # если начинается с www
    if address.startswith("www"):
        address = "http://" + address

    # если не заканчивается на .com
    if not address.endswith(".com"):
        address = address + ".com"

    new_addresses.append(address)

print(new_addresses)