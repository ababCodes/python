phone = input("Enter phone number: ").strip()

if not phone.isdigit():
    print("Invalid: use digits only")
elif len(phone) != 10:
    print("Invalid: must be 10 digits")
elif phone[0] not in "6789":
    print("Invalid: must start with 6, 7, 8 or 9")
else:
    print("Valid phone number")