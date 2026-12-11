def analyze_sales(sales):
    total = sum(sales)

    return {
        "total_sales": total,
        "average_sales": total / len(sales),
        "highest_sale": max(sales),
        "lowest_sale": min(sales)
    }


sales = []

number_of_days = int(input("Enter the number of days: "))

for day in range(number_of_days):
    amount = int(input(f"Enter sales for day {day + 1}: "))
    sales.append(amount)

result = analyze_sales(sales)
print(result)
