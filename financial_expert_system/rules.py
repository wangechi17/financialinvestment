class ExpertSystem:
    def __init__(self, age, income, expenses, savings, risk_profile):
        self.age = age
        self.income = income
        self.expenses = expenses
        self.savings = savings
        self.risk_profile = risk_profile.lower()
        self.disposable_income = self.income - self.expenses
        self.emergency_fund = self.expenses * 6

    # -------------------------------
    # Forward chaining: Recommendation
    # -------------------------------
    def get_risk_category(self):
        if self.risk_profile == 'low':
            return 'Conservative'
        elif self.risk_profile == 'medium':
            return 'Balanced'
        elif self.risk_profile == 'high':
            return 'Aggressive'
        return 'Undefined'

    def recommend_investment(self):
        category = self.get_risk_category()

        if self.disposable_income <= 0:
            return {
                'Error': "Your expenses exceed or equal your income. Reduce expenses or increase income before investing or saving."
            }

        # Savings logic
        if self.savings == 0:
            savings_advice = "You currently have no savings. Start by saving 30% of your disposable income."
            suggested_savings = self.disposable_income * 0.30
        elif self.savings < self.emergency_fund:
            savings_advice = f"You are below your emergency fund target (KES {self.emergency_fund:.2f}). Try saving 20% of your disposable income until you reach it."
            suggested_savings = self.disposable_income * 0.20
        else:
            savings_advice = "You have sufficient savings. Continue saving at least 10% of your disposable income to build long-term wealth."
            suggested_savings = self.disposable_income * 0.10

        # Investment strategy
        if category == 'Aggressive':
            investment_plan = {
                'Stocks': '70%',
                'Crypto': '15%',
                'Bonds': '10%',
                'Emergency Fund Target': f'KES {self.emergency_fund:.2f}'
            }
        elif category == 'Balanced':
            investment_plan = {
                'Stocks': '50%',
                'Bonds': '30%',
                'Mutual Funds': '15%',
                'Emergency Fund Target': f'KES {self.emergency_fund:.2f}'
            }
        else:  # Conservative
            investment_plan = {
                'Bonds': '60%',
                'Fixed Deposits': '20%',
                'Index Funds': '15%',
                'Emergency Fund Target': f'KES {self.emergency_fund:.2f}'
            }

        # Add common advice
        investment_plan['Monthly Disposable Income'] = f'KES {self.disposable_income:.2f}'
        investment_plan['Savings Advice'] = savings_advice
        investment_plan['Suggested Monthly Savings'] = f'KES {suggested_savings:.2f}'

        return investment_plan

    # -------------------------------
    # Backward chaining: Goal checks
    # -------------------------------
    def check_goal(self, goal):
        category = self.get_risk_category()

        if goal == 'HasDisposableIncome':
            return self.disposable_income > 0

        if goal == 'HasEmergencyFund':
            return self.savings >= self.emergency_fund

        if goal == 'IsAggressiveInvestor':
            return category == 'Aggressive'

        if goal == 'IsBalancedInvestor':
            return category == 'Balanced'

        if goal == 'IsConservativeInvestor':
            return category == 'Conservative'

        if goal == 'CanInvestInStocks':
            return self.check_goal('HasDisposableIncome') and \
                   (self.check_goal('IsAggressiveInvestor') or self.check_goal('IsBalancedInvestor'))

        if goal == 'CanInvestInCrypto':
            return self.check_goal('HasDisposableIncome') and \
                   self.check_goal('HasEmergencyFund') and \
                   self.check_goal('IsAggressiveInvestor')

        if goal == 'CanInvestInBonds':
            return self.check_goal('HasDisposableIncome')

        return False
