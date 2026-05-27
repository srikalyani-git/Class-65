def numflipbits():
    x = int(input("Enter your first number:"))

    y = int(input("Enter your second number:"))

    count = 0

    while((x|y)>0):
        if ((x&1) != (y&1)):
            count +=1

        x >>= 1
        y >>= 1

    print(count, "is the number of bits that need to be flipped")

numflipbits()