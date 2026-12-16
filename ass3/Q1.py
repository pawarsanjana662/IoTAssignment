def check_voter(name: str, age: int) -> bool:
    is_eligible = (lambda a: a >= 18)(age)
    if is_eligible:
        print(f"{name} (Age {age}) is eligible to vote.")
    else:
        print(f"{name} (Age {age}) is not eligible to vote.")
    return is_eligible


if __name__ == "__main__":
    check_voter("Aarav", 22)
    check_voter("Diya", 16)
    check_voter("Rohan", 18)
