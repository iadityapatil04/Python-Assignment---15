check_length = lambda s: len(s) > 5

def main():
    data = []
    print("Enter 5 strings:")

    for i in range(5):
        text = input(f"Enter string {i + 1}: ")
        data.append(text)

    result = list(filter(check_length, data))
    print("Strings with length > 5:", result)

if __name__ == "__main__":
    main()