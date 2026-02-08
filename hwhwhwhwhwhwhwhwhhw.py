n = int(input("Enter a number: "))
odd_numbers = []
even_numbers = []
for i in range(1, n):
    if i % 2 == 0:
        even_numbers.append(i)
    else:
        odd_numbers.append(i)
print("Odd numbers:", odd_numbers)
print("Even numbers:", even_numbers)
