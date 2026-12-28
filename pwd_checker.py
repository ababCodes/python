password = input("Enter password: ")
failed = []

if len(password) < 8:
    failed.append("at least 8 characters")
if not any(c.isupper() for c in password):
    failed.append("an uppercase letter")
if not any(c.islower() for c in password):
    failed.append("a lowercase letter")
if not any(c.isdigit() for c in password):
    failed.append("a digit")
if not any(not c.isalnum() and not c.isspace() for c in password):
    failed.append("a special character")
if " " in password:
    failed.append("no spaces")

if failed:
    print("Weak. You need:", ", ".join(failed))
else:
    print("Strong")