def print_advice(user, advice, eligibility=None):
    print("\n==== Personalized Financial Recommendation ====")
    print(f"Hello {user['name']}, here’s your investment guidance:\n")

    if 'Error' in advice:
        print("⚠️ " + advice['Error'])
        return

    # Summary
    print(f"Age: {user['age']} years")
    print(f"Monthly Income: KES {user['income']:.2f}")
    print(f"Monthly Expenses: KES {user['expenses']:.2f}")
    print(f"Current Savings: KES {user['savings']:.2f}")
    print(f"Risk Profile: {user['risk_profile'].capitalize()}\n")

    # Investment plan
    print("---- Investment Plan ----")
    for key, value in advice.items():
        if key not in ["Savings Advice", "Suggested Monthly Savings", "Monthly Disposable Income"]:
            print(f"{key}: {value}")

    # Savings advice
    print("\n---- Savings Advice ----")
    print(advice["Savings Advice"])
    print("Suggested Monthly Savings:", advice["Suggested Monthly Savings"])
    print("Monthly Disposable Income:", advice["Monthly Disposable Income"])

    # Eligibility checks (backward chaining)
    if eligibility:
        print("\n---- Eligibility Checks ----")
        for k, v in eligibility.items():
            status = "✅ Yes" if v else "❌ No"
            print(f"Can invest in {k}? {status}")

    print("=============================================")
