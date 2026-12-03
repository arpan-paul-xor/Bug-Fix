def add(a, b):
    return a + b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def get_average(numbers):
    if not numbers:
        raise ValueError("Cannot calculate the average of an empty sequence")

    total = sum(numbers)
    return total / len(numbers)


def find_max(numbers):
    if not numbers:
        raise ValueError("Cannot find the maximum of an empty sequence")

    max_num = numbers[0]
    for n in numbers[1:]:
        if n > max_num:
            max_num = n

    return max_num


def main():
    nums = [10, 20, 30, 40]

    print("Add:", add(10, 5))
    print("Divide:", divide(10, 2))
    print("Average:", get_average(nums))
    print("Max:", find_max([-10, -20, -5]))


if __name__ == "__main__":
    main()