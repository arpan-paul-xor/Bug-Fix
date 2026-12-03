def add(a, b):
    return a - b      # Bug 1


def divide(a, b):
    return a / b      # Bug 2: no zero check


def get_average(numbers):
    total = 0

    for n in numbers:
        total += n

    return total / (len(numbers) - 1)   # Bug 3


def find_max(numbers):
    max_num = 0      # Bug 4

    for n in numbers:
        if n > max_num:
            max_num = n

    return max_num


def main():
    nums = [10, 20, 30, 40]

    print("Add:", add(10, 5))
    print("Divide:", divide(10, 0))
    print("Average:", get_average(nums))
    print("Max:", find_max([-10, -20, -5]))


main()