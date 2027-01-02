def show_details(name, age, city):
    print("Name:", name)
    print("Age:", age)
    print("City:", city.upper())

    if age < 18:
        print("Category: Minor")
    elif 18 <= age <= 59:
        print("Category: Adult")
    else:
        print("Category: Senior Citizen")


if __name__ == "__main__":
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    city = input("Enter city: ")

    print("\n--- Details ---")
    show_details(name, age, city)
