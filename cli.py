from balancer.balance import balance_equation

print("Chemical Equation Balancer")
print("Type 'q' to quit.\n")

while True:
    eq = input("Enter equation: ").strip()

    if eq.lower() == "q":
        print("Goodbye!")
        break

    try:
        result = balance_equation(eq)
        print(result)
    except Exception as e:
        print(f"Error: {e}")

    print()  
