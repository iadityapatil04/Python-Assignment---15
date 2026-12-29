is_Odd = lambda no: no % 2 != 0

def main():
    data = []
    print("Enter 5 number: ")
    for i in range(5):
        num = int(input(f"Enter number {i + 1}:"))
        data.append(num)

    result = list(filter(is_Odd,data))
    print("Odd numbers",result)

if __name__ == "__main__":
    main()