def calculate_salary():
    basic_salary = float(input("Enter basic salary: "))

    hra = 0.20 * basic_salary
    da = 0.10 * basic_salary
    gross_salary = basic_salary + hra + da

    if gross_salary > 50000:
        bonus = 0.05 * gross_salary
    else:
        bonus = 0.02 * gross_salary

    final_salary = gross_salary + bonus

    print("\n--- Salary Breakdown ---")
    print(f"Basic Salary : {basic_salary:.2f}")
    print(f"Gross Salary : {gross_salary:.2f}")
    print(f"Bonus        : {bonus:.2f}")
    print(f"Final Salary : {final_salary:.2f}")


if __name__ == "__main__":
    calculate_salary()
