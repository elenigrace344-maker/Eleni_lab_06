def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


try:
    with open("date.txt", "r") as f:
        lines = f.readlines()

    if len(lines) < 2:
        print("Invalid file format!")
        exit()

    numbers = list(map(int, lines[0].split()))
    algorithm = lines[1].strip()

    if algorithm == "Insertion":
        sorted_numbers = insertion_sort(numbers.copy())
    elif algorithm == "Merge":
        sorted_numbers = merge_sort(numbers.copy())
    else:
        print("Unknown algorithm!")
        exit()

    with open("date.txt", "a") as f:
        f.write(
            f"\n{algorithm}: {' '.join(map(str, sorted_numbers))}"
        )

    print("Sorting completed!")

except FileNotFoundError:
    print("date.txt not found!")
except ValueError:
    print("Invalid numbers in file!")