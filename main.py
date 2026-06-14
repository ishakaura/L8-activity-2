num = int(input("Enter a number: "))
div = int(input("Enter divisor: "))

if num % div == 0:
    print(num, "is divisible by", div)
else:
    print(num, "is not divisible by", div)