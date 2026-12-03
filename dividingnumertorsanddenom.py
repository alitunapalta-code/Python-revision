numn = int(input("Enter a numerator"))
numd = int(input("Enter a denominator"))

if numn % numd == 0:
    print(numn + "is divisible by" + numd)
else:
    print(numn + "is not divisible by" + numd)