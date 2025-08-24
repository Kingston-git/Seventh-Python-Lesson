num= int(input("Enter a Number: "))
for i in range(num - 1, 0, -1):
        num *= i
print("Result of Recursion is: ", num)