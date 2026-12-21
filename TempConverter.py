# Assignment: Temp Converter
# Reflection: Share what you liked about this assignment? - Not too much. It just felt more like programming when using if statements than just one math formula.
#             Share what you struggled with? - I didn't have too much trouble with anything on this assignment.
#             Explain how the if/else and if/elif/else works and how the differ. Which one did you code for this assignment? - An if/else checks one condition then decides between the two paths. An if/elif/else checks multiple conditions in order then skips the rest if there is a true one. I used both. I used if/elif/else for checking for F or C or invalid input so that it stops checking when it finds a match. I used nested if/else blocks for the max temp limits.
#             Share 3 things you learned on this assignment:
#             1. I learned I need to have the variable on both sides of the or instead of just writing == "F" or "f".
#             2. I learned how to nest an if/else inside another if.
#             3. Uppercase vs. lowercase are completely different strings in Python unless you check both.

# Welcome message
print("DP's Temp Converter:")

# Retrieve inputs
fTempDP = float(input("Enter a temperature: "))
sTempScaleDP = input("Is the temp F for Fahrenheit or C for Celsius? ")

# Convert temperature
if sTempScaleDP == "F" or sTempScaleDP == "f":
    if fTempDP > 212:
        print("Temp can not be > 212")
    else:
        fCelsiusDP = (5.0 / 9) * (fTempDP - 32)
        print("The Celsius equivalent is: ", format(fCelsiusDP, ".1f"))
elif sTempScaleDP == "C" or sTempScaleDP == "c":
    if fTempDP > 100:
        print("Temp can not be > 100")
    else:
        fFahrenheitDP = ((9.0 / 5.0) * fTempDP) + 32
        print("The Fahrenheit equivalent is: ", format(fFahrenheitDP, ".1f"))
else:
    print("You must enter a F or C")
