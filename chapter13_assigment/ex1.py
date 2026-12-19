def bottle_label(count):
    return "bottle" if count == 1 else "bottles"

def main():
    for n in range(99, 0, -1):
        current = f"{n} {bottle_label(n)}"
        if n > 1:
            remaining = f"{n - 1} {bottle_label(n - 1)}"
        else:
            remaining = "No more bottles"

        print(f"{current} of water on the wall!")
        print(f"{current} of water!")
        print("Take one down")
        print("And pass it around")
        print(f"{remaining} of water on the wall!")

        if n > 1:
            print()

if __name__ == "__main__":
    main()