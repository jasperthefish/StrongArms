# Check if the given number is an Armstrong number or not.

number = int(input("Enter a positive integer: "))

power = len(str(number))
str_number = str(number)
result = 0

for i in range(0, power):
    result += (int(str_number[i]))**(int(power))
if result == number:
    print(f"{number} is an Armstrong Number")
else:
    print(f"{number} is not an Armstrong Number")