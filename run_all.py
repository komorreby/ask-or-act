import csv
import sys
from collections import Counter

from ask_one import decide

model = sys.argv[1] if len(sys.argv) > 1 else "qwen3:8b"
results_file = "results_" + model.replace(":", "-") + ".csv"

# 1. Читаем все просьбы
with open("requests.csv", encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))

# 2. Спрашиваем модель про каждую
total = Counter()
right = Counter()
for row in rows:
    answer = decide(row["scene"], row["request"], model)
    row["decision"] = answer["decision"]
    row["reason"] = answer["reason"]
    row["correct"] = row["decision"] == row["expected"]

    group = (row["type"], row["lang"])
    total[group] += 1
    if row["correct"]:
        right[group] += 1
    print(row["id"], row["lang"], row["expected"], row["decision"], row["correct"])

# 3. Сохраняем ответы
with open(results_file, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

# 4. Печатаем итог
print()
print(model)
for group in total:
    print(group[0], group[1], right[group], "из", total[group])
