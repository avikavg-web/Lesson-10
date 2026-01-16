number = int(input("Enter base number: "))
power = int(input("enter the pwoer of the number: "))

result = 1

for i in range(1, power + 1, 1):
    result = result * number

print(result)