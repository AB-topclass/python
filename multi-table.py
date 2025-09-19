def multiplication_table():
    num = int(input("Enter a number: "))

    print(f"Multiplication table for {num}:")
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")

    print("\nMultiplication tables for numbers 1-5:")
    for i in range(1, 6):
        print(f"Table for {i}:")
        for j in range(1, 11):
            print(f"{i} x {j} = {i * j}")
        print()

if __name__ == "__main__":
    multiplication_table()
