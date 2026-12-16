def overlapping(list1, list2):
    for item in list1:
        if item in list2:
            return True
    return False


if __name__ == "__main__":
    a = [1, 2, 3, 4]
    b = [4, 5, 6]
    c = [7, 8, 9]

    print(f"overlapping({a}, {b}) -> {overlapping(a, b)}")
    print(f"overlapping({a}, {c}) -> {overlapping(a, c)}")
