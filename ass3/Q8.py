def filter_long_words(words, length):
    return [word for word in words if len(word) > length]


if __name__ == "__main__":
    sample_words = ["apple", "banana", "kiwi", "strawberry", "fig", "pineapple"]
    min_len = 5
    print("Original words:", sample_words)
    print(f"Words longer than {min_len} characters:", filter_long_words(sample_words, min_len))
