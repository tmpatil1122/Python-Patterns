def hollow_Rectangle(totRows,totCol):
    for i in range(1,totRows+1):
        for j in range(1,totCol+1):
            if(i==1 or i==totRows or j==1 or j==totCol):
                print("*",end=" ")
            else:
                print(" ",end=" ")
        print()

print(hollow_Rectangle(5,5))