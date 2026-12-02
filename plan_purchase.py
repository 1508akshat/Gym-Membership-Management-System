plans = {
    "Monthly": 1000,
    "Quarterly": 2500,
    "Yearly": 8000
}

print("Available Gym Membership Plans")

for plan, price in plans.items():
    print(plan, "- Rs.", price)

choice = input("Enter membership plan: ")

if choice in plans:
    print("Membership purchased successfully!")
    print("Amount: Rs.", plans[choice])
else:
    print("Invalid membership plan")
