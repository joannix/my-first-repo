# Project Finance Model
initial_investment = 5000
cash_flows = [1000, 2000, 3000, 4000]
discount_rate = 0.90  # ERROR: This should be 0.09 (9%)

npv = -initial_investment
for i, cf in enumerate(cash_flows):
    npv += cf / (1 + discount_rate)**(i + 1)

print(f"Project NPV: {npv}")