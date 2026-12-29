is_even = lambda no: no % 2 == 0

def main():
    data = []
    print("Enter 5 numbers:")

    for i in range(5):
        num = int(input(f"Enter number {i + 1}: "))
        data.append(num)

    even_numbers = list(filter(is_even, data))
    print("Count of even numbers:", len(even_numbers))

if __name__ == "__main__":
    main()