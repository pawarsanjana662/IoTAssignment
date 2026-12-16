n = int(input("How many numbers do you want to enter? "))
numbers = []

for i in range(n):
    val = float(input(f"Enter number {i + 1}: "))
    numbers.append(val)

if numbers:
    largest = numbers[0]
    for num in numbers[1:]:
        if num > largest:
            largest = num
    print("List entered:", numbers)
    print("Largest number:", largest)
else:
    print("The list is empty.")
