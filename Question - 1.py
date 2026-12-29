
square = lambda no: no ** 2
def main():
    
    data = []
    print("Enter 5 numbers: ")

    for i in range(5):

        num = (int(input(f"Enter number {i + 1}: ")))
        data.append(num)

    result = list(map(square, data))
    print("List of squares:", result)

if __name__ == "__main__":
    main()