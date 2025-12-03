n = 5

symbols = ["*", "+", "-", "."]

for i in range(n):

    print(" " * (n - i - 1), end="")
    for j in range(2 * i + 1):
        print(symbols[j % 4], end=" ")
    print()
