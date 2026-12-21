grades = {"Аня": 85, "Борис": 54, "Вера": 91}
for name, score in grades.items():
    if score >= 60:
        print(name, "—", score)