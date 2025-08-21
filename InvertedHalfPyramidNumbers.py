def inverted_half_numbers(n):
    for i in range(1,n+1):
        for j in range(1,n-i+2):
            print(j,end=" ")
        print()

print(inverted_half_numbers(5))