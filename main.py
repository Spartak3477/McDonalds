import pandas as pd
import matplotlib.pyplot as plt
import itertools

# 1. Load data
data = pd.read_csv("menu.csv")

# Remove missing values
data = data.dropna()

# 2. Define healthy limits
# Based on general dietary guidelines
CALORIES_LIMIT = 600
FAT_LIMIT = 20
SODIUM_LIMIT = 800

# 3. Filter healthy single items
healthy_items = data[
    (data["Calories"] <= CALORIES_LIMIT) &
    (data["Total Fat"] <= FAT_LIMIT) &
    (data["Sodium"] <= SODIUM_LIMIT)
]

print(f"Кількість здорових продуктів в меню: {len(healthy_items)}")

# 4. Breakfast analysis
breakfast = data[data["Category"] == "Breakfast"]
healthy_breakfast = breakfast[
    (breakfast["Calories"] <= CALORIES_LIMIT) &
    (breakfast["Total Fat"] <= FAT_LIMIT) &
    (breakfast["Sodium"] <= SODIUM_LIMIT)
]

# Зверніть увагу: якщо датафрейм порожній (немає здорових сніданків),
# то healthy_breakfast.empty поверне True.
# Логічніше було б написати "if healthy_breakfast.empty:" без "not",
# але нижче залишено оригінальну логіку з вашого скриншоту:
if not healthy_breakfast.empty:
    print("Здорових сніданків не виявлено.")
else:
    print("Є декілька комбінацій здорових сніданків.")

# 5. Find healthy 2-item combinations
breakfast_list = breakfast.to_dict("records")
valid_combinations = []

for combo in itertools.combinations(breakfast_list, 2):
    # Тут виправлено відступи — ці рядки мають бути всередині циклу for
    total_calories = combo[0]["Calories"] + combo[1]["Calories"]
    total_fat = combo[0]["Total Fat"] + combo[1]["Total Fat"]
    total_sodium = combo[0]["Sodium"] + combo[1]["Sodium"]

    # Ця умова теж має перевірятися всередині циклу для кожної пари продуктів
    if (total_calories <= CALORIES_LIMIT and
            total_fat <= FAT_LIMIT and
            total_sodium <= SODIUM_LIMIT):
        valid_combinations.append(
            (combo[0]["Item"], combo[1]["Item"])
        )

print(f"Number of healthy breakfast combinations: {len(valid_combinations)}")
# 6. Visualization
plt.figure(figsize=(8, 6))
plt.hist(data["Calories"], bins=25)
plt.title("Calories Distribution in McDonald's Menu")
plt.xlabel("Calories")
plt.ylabel("Number of Items")
plt.show()

plt.figure(figsize=(8, 6))
plt.scatter(data["Total Fat"], data["Calories"], alpha=0.5)
plt.title("Fat vs Calories")
plt.xlabel("Total Fat (g)")
plt.ylabel("Calories")
plt.show()