# Assignment: Compound Interest
# Reflection: Share what you liked about this assignment? - This assignment brought me no enjoyment.
#             Share what you struggled with? - I did not struggle with this assignment.
#             Why did you have to use () on the formula to calculate FV? - Because the order of PEMDAS dictates that exponets happen before addition and/or multiplication. This question confuses me. Is this assignment testing my programming skills or my math knowledge?
#             Share exactly 3 things you learned on this assignment:
#             1. I learned that this professor enforces weirdly strict variable naming rules. Almost missed that.
#             2. I learned that wrapping format() in str() is redundant.
#             3. After additional research, I learned that the rule mentioned in answer 1 is actually hungarian notation. I also learned that I do not like hungarian notation.

# Retrieve inputs
fStartingPrincipalDP = float(input("Enter the starting principal: "))
fAnnualInterestRateDP = float(input("Enter the annual interest rate: "))
iTimesCompoundedDP = int(input("How many times per year is the interest compounded? "))
iYearsDP = int(input("For how many years will the account earn interest? "))

#Calculate future value
fFutureValueDP = fStartingPrincipalDP * (1 + fAnnualInterestRateDP / 100 / iTimesCompoundedDP) ** (iTimesCompoundedDP * iYearsDP)

#Display ouput
print("At the end of "+str(iYearsDP)+" years you will have $ "+format(fFutureValueDP, ",.2f"))
