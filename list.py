names = []

while True:
    s = input("Enter a string (type 'N' to exit): ").strip()
    if s.lower() == "n":
        break
    if s:
        names.append(s)

print("List:", names)
print("Count:", len(names))