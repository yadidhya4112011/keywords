x = int(input("Enter a number: "))
while x > 0:
    x = x - 1 
    if x % 2 == 0:
        continue

    print("\n Current value is: ", x)

print("\n Good bye!")     