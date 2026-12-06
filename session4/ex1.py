def get_positive_int():
    t = input("Enter a positive integer: ").strip()

    if t.isdigit():
        number = int(t)
        if number > 0:
            return number

    return 0

result = get_positive_int()

if result == 0:
    print(" enter a valid positive integer greater than 0.")
else:
    print(f"valid positive integer: {result}")