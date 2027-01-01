
n = int(input("Enter a number: "))

if n < 1:
    print("Invalid input. N must be 1 or more.")
else:
    a = 0
    b = 1

    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b
