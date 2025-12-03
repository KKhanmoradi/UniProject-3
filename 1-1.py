def pattern1(n):
    for i in range(1, n + 1):
        if i % 2 == 1:  
            for j in range(1, i * 2, 2):
                print(j, end=" ")
        else:  
            for j in range(2, (i + 1) * 2, 2):
                print(j, end=" ")
        print()

    for i in range(n - 1, 0, -1):
        if i % 2 == 1:
            for j in range(1, i * 2, 2):
                print(j, end=" ")
        else:
            for j in range(2, (i + 1) * 2, 2):
                print(j, end=" ")
        print()

pattern1(5)