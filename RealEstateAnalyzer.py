# Assignment: Real Estate with Lists
# Reflection: Share what you liked about this assignment? - I really enjoyed creating the real estate analyzer project because the list allowed the program to accept as many property sales as needed without locking the user into a fixed number of prompts upfront. Reusing getFloatInput from the paint estimator project also kept the main loop clean, while Python's built-in min, max, and sum functions handled the summary calculations in one line each.
#             Share what you struggled with? - The most challenging part was getting my custom getMedian function to work properly with an even number of property sales entries. It took extra debugging since Python uses zero-based indexing, so after dividing the list count by two with integer division I had to remember that the two middle values sit at that index and the one right before it. Getting the currency columns to line up with the sample output also took a few test runs.
#             What is a list and how does it work? - A Python list is a mutable, ordered collection written with square brackets that stores multiple values under one variable name and can grow or shrink while the program runs. Every element has a zero-based index starting at 0, so you can append new items inside a loop, sort them from smallest to largest with sort(), and read any item directly by its index.
#             Give an example of how a list could be used in one of your previous projects? - In my previous Paint Job Estimator project, I could use a list to store the wall square footage for each room in a customer's house so they could keep entering rooms until they type N. Then sum() could add up all the rooms to calculate the total gallons of paint and labor cost for the whole house.


# Prompt for a positive non-zero float value with error handling
def getFloatInput(sPromptDP):
    fValueDP = 0.0
    while fValueDP <= 0:
        try:
            fValueDP = float(input(sPromptDP))
            if fValueDP <= 0:
                print("Input a number that is greater than 0.\n")
        except ValueError:
            print("Input a number that is greater than 0.\n")
    return fValueDP


# Calculate the median value of a sorted list of numbers
def getMedian(lstSalesDP):
    iCountDP = len(lstSalesDP)
    iMidIndexDP = iCountDP // 2
    if iCountDP % 2 != 0:
        fMedianDP = float(lstSalesDP[iMidIndexDP])
    else:
        fMedianDP = (lstSalesDP[iMidIndexDP] + lstSalesDP[iMidIndexDP - 1]) / 2.0
    return fMedianDP


# Main program logic for property sales input and analytics summary
def main():
    lstSalesDP = []
    sAnotherDP = "Y"

    # Collect property sales until the user enters N or n
    while sAnotherDP == "Y" or sAnotherDP == "y":
        fSalesPriceDP = getFloatInput("Enter property sales value: ")
        lstSalesDP.append(fSalesPriceDP)

        sAnotherDP = input("Enter another value Y or N: ")
        while sAnotherDP != "Y" and sAnotherDP != "y" and sAnotherDP != "N" and sAnotherDP != "n":
            sAnotherDP = input("Enter another value Y or N: ")

    # Sort sales values from smallest to largest
    lstSalesDP.sort()

    # Output each sorted property sale formatted as currency
    iPropertyNumDP = 1
    for fSaleValueDP in lstSalesDP:
        print("Property " + str(iPropertyNumDP) + " $" + format(fSaleValueDP, "13,.2f"))
        iPropertyNumDP += 1

    # Calculate summary analytics using list summary functions and getMedian
    fMinDP = min(lstSalesDP)
    fMaxDP = max(lstSalesDP)
    fTotalDP = sum(lstSalesDP)
    fAverageDP = fTotalDP / len(lstSalesDP)
    fMedianDP = getMedian(lstSalesDP)
    fCommissionDP = fTotalDP * .03

    # Display formatted summary analytics
    print("Minimum:    $" + format(fMinDP, "13,.2f"))
    print("Maximum:    $" + format(fMaxDP, "13,.2f"))
    print("Total:      $" + format(fTotalDP, "13,.2f"))
    print("Average:    $" + format(fAverageDP, "13,.2f"))
    print("Median:     $" + format(fMedianDP, "13,.2f"))
    print("Commission: $" + format(fCommissionDP, "13,.2f"))


# Call the main function
main()
