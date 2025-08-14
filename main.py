def calculate_monthly_taxes():
    """
    A simple script to calculate how much tax to put aside each month and show net income and percentages.

    The annual taxes are:
      - CAS: 24,300 RON (fixed sum per year)
      - CASS: 24,300 RON (fixed sum per year)
      - Income tax: 10% of monthly gross

    This script:
      - Divides CAS and CASS into 12 equal parts (monthly)
      - Adds 10% of the current month's gross to the total tax
      - Shows total tax, net income, and tax percentages
    """

    # Fixed yearly taxes
    CAS_YEARLY = 24300
    CASS_YEARLY = 24300

    # Calculate monthly portion for CAS and CASS
    cas_monthly = CAS_YEARLY / 12
    cass_monthly = CASS_YEARLY / 12

    while True:
        user_input = input("Enter this month's gross income (or type 'exit' to quit): ")

        if user_input.lower() == "exit":
            print("Exiting the tax calculator.")
            break

        try:
            monthly_gross = float(user_input)
        except ValueError:
            print("Invalid input. Please enter a valid number or 'exit'.")
            continue

        if monthly_gross <= 0:
            print("Gross income must be a positive number. Please try again.\n")
            continue

        # Calculate the 10% tax for the monthly gross
        income_tax_10_percent = 0.10 * monthly_gross

        # Calculate total tax to set aside this month
        total_monthly_tax = cas_monthly + cass_monthly + income_tax_10_percent

        # Calculate net income (gross income minus total taxes)
        net_income = monthly_gross - total_monthly_tax

        # Calculate percentages
        tax_percentage = (total_monthly_tax / monthly_gross) * 100
        remaining_percentage = (net_income / monthly_gross) * 100

        # Display results
        print(f"\nFor this month:")
        print(f"  - Gross Income: {monthly_gross:.2f} RON")
        print(f"  - CAS portion to set aside: {cas_monthly:.2f} RON")
        print(f"  - CASS portion to set aside: {cass_monthly:.2f} RON")
        print(f"  - 10% tax on gross: {income_tax_10_percent:.2f} RON")
        print("  ------------------------------------------")
        print(f"  Total Tax to put aside: {total_monthly_tax:.2f} RON")
        print(f"  Net Income (after tax): {net_income:.2f} RON")
        print(f"  Percentage of gross going to tax: {tax_percentage:.2f}%")
        print(f"  Percentage of gross remaining: {remaining_percentage:.2f}%\n")
        print("------------------------------------------------------------")


if __name__ == "__main__":
    calculate_monthly_taxes()
