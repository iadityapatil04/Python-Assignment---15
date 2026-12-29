from functools import reduce

multiply = lambda a, b: a * b

def main():
    data = []
    print("Enter 5 numbers:")

    for i in range(5):
        num = int(input(f"Enter number {i + 1}: "))
        data.append(num)

    result = reduce(multiply, data)
    print("Product of all elements:", result)

if __name__ == "__main__":
    main()