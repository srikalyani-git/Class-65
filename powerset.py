import math
def printset(set,size):
    totalsubset = (int)(math.pow(2,size))

    for i in range(0,totalsubset):
        for j in range(0,size):
            if((i&(1<<j))>0):
                print(set[j],end="")
        print("\n")

size = int(input("Number of elements:"))
set = []
for i in range(size):
    inp = int(input("Enter your element:"))
    set.append(inp)
printset(set,size)