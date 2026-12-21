text = "Иванов Иван Иванович"
parts = text.split()
for part in parts:
    print(part)
    
result = " | ".join(parts)
print(result)