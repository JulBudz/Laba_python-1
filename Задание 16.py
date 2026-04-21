import random
import itertools
from datetime import datetime, timedelta

teams = [
    "Команда 1", "Команда 2", "Команда 3", "Команда 4",
    "Команда 5", "Команда 6", "Команда 7", "Команда 8",
    "Команда 9", "Команда 10", "Команда 11", "Команда 12",
    "Команда 13", "Команда 14", "Команда 15", "Команда 16"
]

random.shuffle(teams)

groups = []
for i in range(0, 16, 4):
    groups.append(teams[i:i+4])

print("Группы:")
for i, group in enumerate(groups, 1):
    print("Группа", i, ":", group)

print("\nКалендарь игр:")

start_date = datetime(2026, 9, 14, 22, 45)

game_date = start_date

for group_number, group in enumerate(groups, 1):
    print("\nГруппа", group_number)

    matches = list(itertools.combinations(group, 2))

    for match in matches:
        print(match[0], "-", match[1], "-", game_date.strftime("%d/%m/%Y, %H:%M"))
        game_date += timedelta(days=14)