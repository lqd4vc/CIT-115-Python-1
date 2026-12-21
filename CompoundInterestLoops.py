# Assignment: Compound Interest with Loops

# Prompt for original deposit
fDepositDP = 0
while fDepositDP <= 0:
    try:
        fDepositDP = float(input("What is the Original Deposit (positive value): "))
        if fDepositDP <= 0:
            print("Input must a positive numeric value")
    except ValueError:
        print("Input must a positive numeric value")

# Prompt for interest rate
fInterestRateDP = 0
while fInterestRateDP <= 0:
    try:
        fInterestRateDP = float(input("What is the Interest Rate (positive value): "))
        if fInterestRateDP <= 0:
            print("Input must a positive numeric value")
    except ValueError:
        print("Input must a positive numeric value")

# Prompt for number of months
iMonthsDP = 0
while iMonthsDP <= 0:
    try:
        iMonthsDP = int(input("What is the Number of Months (positive value): "))
        if iMonthsDP <= 0:
            print("Input must a positive numeric value")
    except ValueError:
        print("Input must a positive numeric value")

# Prompt for goal amount
fGoalDP = -1
while fGoalDP < 0:
    try:
        fGoalDP = float(input("What is the Goal Amount (can enter 0 but not negative)): "))
        if fGoalDP < 0:
            print("Input must 0 or greater")
    except ValueError:
        print("Input must 0 or greater")

# Calculate monthly interest rate
fMonthlyRateDP = (fInterestRateDP / 100) / 12

# Calculate monthly account balance
fAccountBalanceDP = fDepositDP
for iMonthDP in range(1, iMonthsDP + 1):
    fAccountBalanceDP += fAccountBalanceDP * fMonthlyRateDP
    print("Month: ", iMonthDP, " Account Balance is: $", format(fAccountBalanceDP, ",.2f"))

# Calculate months to reach goal
if fGoalDP > 0:
    fAccountBalanceDP = fDepositDP
    iGoalMonthsDP = 0
    while fAccountBalanceDP < fGoalDP:
        fAccountBalanceDP += fAccountBalanceDP * fMonthlyRateDP
        iGoalMonthsDP += 1
    print("It will take: ", format(iGoalMonthsDP, ",d"), " months to reach the goal of $", format(fGoalDP, ",.2f"))
