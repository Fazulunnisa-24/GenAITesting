import csv

with open(r"C:\Users\meern\OneDrive\Desktop\genai\day6\results.csv", newline='', encoding="utf-8") as file:
    for row in csv.DictReader(file):
        print(row.get("id"), row.get("status"))

