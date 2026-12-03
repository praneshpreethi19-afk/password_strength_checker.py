import re

pwd = input("Enter password: ")
tips = []

if len(pwd) < 8:
    tips.append("Use at least 8 characters")
if not re.search(r"[A-Z]", pwd):
    tips.append("Add an uppercase letter")
if not re.search(r"[a-z]", pwd):
    tips.append("Add a lowercase letter")
if not re.search(r"\d", pwd):
    tips.append("Add a number")
if not re.search(r"[^A-Za-z0-9]", pwd):
    tips.append("Add a special character")

score = 5 - len(tips)
levels = ["Weak", "Weak", "Moderate", "Moderate", "Strong", "Very Strong"]

print(f"Strength: {levels[score]}")
if tips:
    print("Improvements:", ", ".join(tips))
