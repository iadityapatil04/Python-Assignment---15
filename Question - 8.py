div_by_3_and_5 = lambda no: no % 3 == 0 and no % 5 == 0

def main():
    data = []
    print("Enter 5 numbers:")

    for i in range(5):
        num = int(input(f"Enter number {i + 1}: "))
        data.append(num)

    result = list(filter(div_by_3_and_5, data))
    print("Divisible by both 3 and 5:", result)

if __name__ == "__main__":
    main()