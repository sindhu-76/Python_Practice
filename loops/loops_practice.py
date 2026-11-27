count = int(input("Enter a limit:"))
if count <= 0:
    print("Please enter a count of at least 1.")
else:
    total = 0
    even_count = 0
    odd_count = 0
    for position in range(1, count + 1):
        print("Number", position)
        number = int(input("Enter a whole number: "))
        total = total + number
        if number % 2 == 0:
            even_count = even_count + 1
        else:
            odd_count = odd_count + 1
        if position == 1:
            largest = number
            smallest = number
        else:
            if number > largest:
                largest = number
            if number < smallest:
                smallest = number

    print()
    print("Final report")
    print("Sum:", total)
    print("Even numbers:", even_count)
    print("Odd numbers:", odd_count)
    print("Largest number:", largest)
    print("Smallest number:", smallest)