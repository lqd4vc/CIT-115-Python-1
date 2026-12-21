# Assignment: Paint Estimator
# Reflection: Share what you liked about this assignment? - Putting the input validation inside getFloatInput was useful so I did not have to copy and paste the same while and try/except loop five separate times like on the loops assignment. Writing the final estimate out to a text file also made it feel more like an actual program.
#             Share what you struggled with? - Keeping all the parameters in the right order when passing values between main and the helper functions took some careful checking, along with making sure every local variable and parameter had the right data type prefix and my initials.
#             Explain in your own words what a function is and how to code and use one? - A function is a reusable block of code with its own name that performs one specific task when called. In Python you code one using def, the function name, any parameters in parentheses, a colon, and the indented body (using return if it sends a value back), and you use it by calling its name with the needed arguments.
#             In your own words share 2 reasons why you should code functions:
#             1. Functions prevent duplicate code, such as reusing getFloatInput for all five numeric prompts instead of writing five separate validation loops.
#             2. Splitting a program into smaller functions makes the logic easier to read, test, and fix one part at a time.

import math


# Prompt for a positive non-zero float value with error handling
def getFloatInput(sPromptDP):
    fValueDP = 0.0
    while fValueDP <= 0:
        try:
            fValueDP = float(input(sPromptDP))
            if fValueDP <= 0:
                print("Input must be a positive numeric value")
        except ValueError:
            print("Input must be a positive numeric value")
    return fValueDP


# Calculate whole gallons of paint needed rounded up
def getGallonsOfPaint(fWallSpaceDP, fFeetPerGallonDP):
    return math.ceil(fWallSpaceDP / fFeetPerGallonDP)


# Calculate total labor hours required for the job
def getLaborHours(fLaborHoursPerGallonDP, iTotalGallonsDP):
    return float(fLaborHoursPerGallonDP * iTotalGallonsDP)


# Calculate total labor cost for the job
def getLaborCost(fTotalLaborHoursDP, fLaborChargePerHourDP):
    return float(fTotalLaborHoursDP * fLaborChargePerHourDP)


# Calculate total paint cost for the job
def getPaintCost(iTotalGallonsDP, fPaintPriceDP):
    return float(iTotalGallonsDP * fPaintPriceDP)


# Determine state sales tax rate
def getSalesTax(sStateDP):
    if sStateDP == "CT" or sStateDP == "ct":
        fTaxRateDP = .06
    elif sStateDP == "MA" or sStateDP == "ma":
        fTaxRateDP = .0625
    elif sStateDP == "ME" or sStateDP == "me":
        fTaxRateDP = .085
    elif sStateDP == "NH" or sStateDP == "nh":
        fTaxRateDP = .0
    elif sStateDP == "RI" or sStateDP == "ri":
        fTaxRateDP = .07
    elif sStateDP == "VT" or sStateDP == "vt":
        fTaxRateDP = .06
    else:
        fTaxRateDP = 0.0
    return fTaxRateDP


# Display formatted cost estimate to screen and write to output file
def showCostEstimate(iTotalGallonsDP, fTotalLaborHoursDP, fPaintCostDP, fLaborCostDP, fTaxRateDP, sCustomerLastNameDP):
    fTaxAmountDP = (fPaintCostDP + fLaborCostDP) * fTaxRateDP
    fTotalCostDP = fPaintCostDP + fLaborCostDP + fTaxAmountDP
    sFileNameDP = sCustomerLastNameDP + "_PaintJobOutput.txt"

    print("Gallons of paint: " + str(iTotalGallonsDP))
    print("Hours of labor: " + format(fTotalLaborHoursDP, ".1f"))
    print("Paint charges: $" + format(fPaintCostDP, ",.2f"))
    print("Labor charges: $" + format(fLaborCostDP, ",.2f"))
    print("Tax: $" + format(fTaxAmountDP, ",.2f"))
    print("Total cost: $" + format(fTotalCostDP, ",.2f"))

    fOutFileDP = open(sFileNameDP, "w")
    fOutFileDP.write("Gallons of paint: " + str(iTotalGallonsDP) + "\n")
    fOutFileDP.write("Hours of labor: " + format(fTotalLaborHoursDP, ".1f") + "\n")
    fOutFileDP.write("Paint charges: $" + format(fPaintCostDP, ",.2f") + "\n")
    fOutFileDP.write("Labor charges: $" + format(fLaborCostDP, ",.2f") + "\n")
    fOutFileDP.write("Tax: $" + format(fTaxAmountDP, ",.2f") + "\n")
    fOutFileDP.write("Total cost: $" + format(fTotalCostDP, ",.2f") + "\n")
    fOutFileDP.close()

    print("File: " + sFileNameDP + " was created.")


# Main program logic
def main():
    fWallSpaceDP = getFloatInput("Enter wall space in square feet: ")
    fPaintPriceDP = getFloatInput("Enter paint price per gallon: ")
    fFeetPerGallonDP = getFloatInput("Enter feet per gallon: ")
    fLaborHoursPerGallonDP = getFloatInput("How many labor hours per gallon: ")
    fLaborChargePerHourDP = getFloatInput("Labor charge per hour: ")
    sStateDP = input("State job is in: ")
    sCustomerLastNameDP = input("Customer Last Name: ")

    iTotalGallonsDP = getGallonsOfPaint(fWallSpaceDP, fFeetPerGallonDP)
    fTotalLaborHoursDP = getLaborHours(fLaborHoursPerGallonDP, iTotalGallonsDP)
    fPaintCostDP = getPaintCost(iTotalGallonsDP, fPaintPriceDP)
    fLaborCostDP = getLaborCost(fTotalLaborHoursDP, fLaborChargePerHourDP)
    fTaxRateDP = getSalesTax(sStateDP)

    showCostEstimate(iTotalGallonsDP, fTotalLaborHoursDP, fPaintCostDP, fLaborCostDP, fTaxRateDP, sCustomerLastNameDP)


# Call the main function
main()
