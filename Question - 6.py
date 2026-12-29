from functools import reduce
find_min = lambda a,b: a if a<b else b

def main():
    data=[]
    print("Enter 5 numbers")
    for i in range(5):
        num = int(input(f"Enter number {i + 1}: "))
        data.append(num)
    result = reduce(find_min, data)
    print("Minimum element: ",result)

if __name__ == "__main__":
    main()