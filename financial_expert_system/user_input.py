from rules import ExpertSystem   # Import ExpertSystem from rules.py

def get_user_profile():
    print("---- Enter Your Financial Details ----")
    name = input("Name: ")
    age = int(input("Age: "))
    income = float(input("Monthly Income (KES): "))
    expenses = float(input("Monthly Expenses (KES): "))  
    savings = float(input("Current Savings (KES): "))
    
    print("Risk Profile (low / medium / high):")
    risk_profile = input("Enter your risk tolerance: ").strip().lower()
    
    return {
        'name': name,
        'age': age,
        'income': income,
        'expenses': expenses,   
        'savings': savings,
        'risk_profile': risk_profile
    }

if __name__ == "__main__":
    user = get_user_profile()

    system = ExpertSystem(
        age=user['age'],
        income=user['income'],
        expenses=user['expenses'],
        savings=user['savings'],
        risk_profile=user['risk_profile']
    )

    print(f"\nHello {user['name']}, here’s your financial analysis:\n")

    # Forward chaining (recommendation)
    print("---- Recommended Investment Plan ----")
    plan = system.recommend_investment()
    for key, value in plan.items():
        print(f"{key}: {value}")

    # Backward chaining (eligibility)
    print("\n---- Eligibility Checks ----")
    print("Can you invest in Crypto?   →", system.check_goal('CanInvestInCrypto'))
    print("Can you invest in Stocks?   →", system.check_goal('CanInvestInStocks'))
    print("Can you invest in Bonds?    →", system.check_goal('CanInvestInBonds'))
