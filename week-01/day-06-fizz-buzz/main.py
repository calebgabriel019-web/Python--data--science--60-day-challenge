def fizz_buzz():
    while True:
        try:
            n = int(input("Enter a number: "))
            if n <= 0:
                print("Please enter a positive integer greater than zero.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")
    results = []
    for i in range(1, n + 1):
        if  i % 3 == 0 and i % 5 == 0:
            results.append("FizzBuzz")
        elif i % 3 == 0:
            results.append("Fizz")
        elif i % 5 == 0:
            results.append("Buzz")
        else:
            results.append(i)
    return results
print(fizz_buzz())