import random


def random_numbers(count, low=0, high=100):
    return [random.randint(low, high) for _ in range(count)]

def bubble_sort(seznam):
    numbers = seznam.copy()
    n = len(numbers)
    for i in range(n):
        for j in range(len(seznam)-1):
            if seznam[j] > seznam[j+1]:
                seznam[j], seznam[j+1] = seznam[j+1], seznam[j]

    return numbers

def main():
    seznam1 = [5, 1, 4, 2, 8]
    print(f"Původní: {seznam1}")
    print(f"Seřazený: {bubble_sort(seznam1)}")


if __name__ == "__main__":

    main()
