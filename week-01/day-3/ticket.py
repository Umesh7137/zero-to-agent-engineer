age = int(input("Age: "))
day = input("Day: ")

price = 12.00

if age < 13:
    price = 8.00
elif age >= 65:
    price = 9.00

if day.lower() == "tuesday":
    price = price - 2.00

print(f"Ticket: ${price:.2f}")
