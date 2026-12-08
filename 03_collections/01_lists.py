"""Lists: ordered, mutable sequences."""


def main() -> None:
    a = [10, 1, 0, 5, -1]
    a.append(7)
    a.extend([8, 9])
    a.insert(0, 100)
    print(a)

    print(a.pop(), a.pop(0), a)
    a.remove(0)  # removes the first matching value
    print(a, "| index of 5:", a.index(5), "| count of 1:", a.count(1))

    # Slicing returns a new list; slice assignment edits in place
    nums = list(range(10))
    print(nums[2:5], nums[::-1], nums[-3:])
    nums[2:5] = ["a", "b"]
    print(nums)
    del nums[::2]
    print(nums)

    # sort() works in place and returns None, sorted() returns a new list
    words = ["banana", "Apple", "cherry", "date"]
    print(sorted(words), sorted(words, key=str.lower), sorted(words, key=len, reverse=True))
    words.sort(key=lambda w: w[-1])
    print(words)

    # Useful built-ins
    marks = [67, 89, 45, 92, 78]
    print(len(marks), sum(marks), min(marks), max(marks), sum(marks) / len(marks))
    print(any(m > 90 for m in marks), all(m > 40 for m in marks))

    # Removing duplicates while keeping order
    data = [1, 2, 3, 4, 4, 5, 6, 7, 6, 7, 1]
    print(list(dict.fromkeys(data)))

    # Missing values in a sorted sequence
    seq = [1, 2, 3, 5, 6, 8, 9, 10]
    print(sorted(set(range(seq[0], seq[-1] + 1)) - set(seq)))

    # Nested lists: build a grid with a comprehension, not [[0] * 3] * 3
    wrong = [[0] * 3] * 3
    wrong[0][0] = 1
    right = [[0] * 3 for _ in range(3)]
    right[0][0] = 1
    print("shared rows:", wrong, "| independent rows:", right)


if __name__ == "__main__":
    main()
