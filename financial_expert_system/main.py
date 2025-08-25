from user_input import get_user_profile
from rules import ExpertSystem
from recommendations import print_advice

def main():
    user = get_user_profile()

    # Create ExpertSystem object
    system = ExpertSystem(
        age=user['age'],
        income=user['income'],
        expenses=user['expenses'],   
        savings=user['savings'],
        risk_profile=user['risk_profile']
    )

    # Forward chaining (investment recommendation)
    advice = system.recommend_investment()

    # Backward chaining (eligibility checks)
    eligibility = {
        'Crypto': system.check_goal('CanInvestInCrypto'),
        'Stocks': system.check_goal('CanInvestInStocks'),
        'Bonds': system.check_goal('CanInvestInBonds')
    }

    # Print results
    print_advice(user, advice, eligibility)

if __name__ == '__main__':
    main()
