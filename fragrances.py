import csv
import os.path
import random
from datetime import date

class Fragrance:
    def __init__(self, brand: str, name: str, dupeOf: str, price: float):
        self.brand = brand
        self.name = name
        self.dupeOf = dupeOf
        self.price = price

    def __str__(self):
        return f"{self.brand}, {self.name}, {self.dupeOf}, {self.price}"

    @staticmethod
    def mostExpensive(fragrances: list["Fragrance"]):
        return max(fragrances, key=lambda item: item.price)

    @staticmethod
    def leastExpensive(fragrances: list["Fragrance"]):
        return min(fragrances, key=lambda item: item.price)

    @staticmethod
    def average(fragrances: list["Fragrance"]):
        total = 0.0
        for item in fragrances:
            total += item.price

        return total / len(fragrances)

    @staticmethod
    def randomFragrance(fragrances: list["Fragrance"]):
        rand = random.choice(fragrances)
        return rand

    @staticmethod
    def sortByName(fragrances: list["Fragrance"]):
        sortedList = sorted(fragrances, key=lambda item: item.name)
        return sortedList

if __name__ == "__main__":
    os.chdir("/Users/mohsinazmi/Desktop/fragrancePython")
    fragrances = []
    with open("fragrances.csv", "r", encoding="UTF-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            fragrances.append(Fragrance(
                row["brand"],
                row["name"],
                row["dupeOf"],
                float(row["price"]) if row["price"] else 0.0)
            )

    total = 0.0
    sortedList = Fragrance.sortByName(fragrances)

    print(f"\n---Fragrances in Collection ---\n")
    for item in sortedList:
        print(
            f"---{item.brand}, {item.name}--- Cost: {item.price} OMR. Dupe Of: {item.dupeOf}"
        )
        total += item.price

    print(f"\nCollection size: {len(fragrances)}")
    print(f"\nTotal Cost: {total:.2f} Omani Rials")
    print(f"Total Cost: {(total * 2.6):.2f} USD")

    expensive = Fragrance.mostExpensive(fragrances)
    least = Fragrance.leastExpensive(fragrances)
    average = Fragrance.average(fragrances)

    print(f'\nMost expensive fragrance in collection is:\n"{expensive.brand} - {expensive.name}"'
          f' it cost {expensive.price:.2f} Omani Rials')

    print(f'\nLeast expensive fragrance in collection is:\n"{least.brand} - {least.name}"'
          f' it cost {least.price:.2f} Omani Rials')

    print(f"\nThe average cost per fragrance is: {average:.2f} Omani Rials")

    todaysDate = str(date.today())
    availableFragrances = []

    if os.path.exists("todaysfragrance.txt") and os.path.getsize("todaysfragrance.txt") > 0:
        with open("todaysfragrance.txt", "r", encoding="UTF-8") as file:
            content = file.read()
            previous = content.split(",")
            if previous[0] == todaysDate:
                print(f"Todays Fragrance: ---{previous[1]} - {previous[2]}---")
            else:
                availableFragrances = []
                for item in fragrances:
                    availableFragrances.append(item)
                    if item.name == previous[2]:
                        availableFragrances.remove(item)

                rand = Fragrance.randomFragrance(availableFragrances)
                with open("todaysfragrance.txt", "w", encoding="UTF-8") as file:
                    file.write(f"{todaysDate},{rand.brand},{rand.name}")
                    print(f"{todaysDate}, ---{rand.brand} - {rand.name}---")
    else:
        rand = Fragrance.randomFragrance(fragrances)
        with open("todaysfragrance.txt", "w", encoding="UTF-8") as file:
            file.write(f"{todaysDate},{rand.brand},{rand.name}")
            print(f"{todaysDate}, ---{rand.brand} - {rand.name}---")

