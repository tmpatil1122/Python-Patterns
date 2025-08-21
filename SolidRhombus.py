def solid_Rhombus(n):
    for i in range(1,n+1):
        for j in range(1,n-i+1):
            print(" ",end=" ")
        for j in range(1,n+1):
            print("*",end=" ")
        print()

print(solid_Rhombus(5))