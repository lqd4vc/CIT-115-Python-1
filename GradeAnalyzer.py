# Assignment: Grade Analyzer
# Reflection: Share what you liked about this assignment? - Learning how to get rid of the lowest value but only calculating the average once was good practice.
#             Share what you struggled with? - Figuring out the logic was simple. Just doing all the 12 elifs for the letter grades without screwing up and having a typo was tedious.
#             Share how you figured out to the drop the lowest grade and how many if statements - To do Y, I checked if test 1 was <= the other 3, then test 2 <= 3 and 4, then test 3 <= 4 to store the lowest value into a variable and set test count to 3. To do N, I set the lowest value to 0 and set test count to 4 so the only time average is calculated is at the end. Used 2 if statements to drop the lowest grade, an outer if/else to check for Y or N and an if/elif/else inside that with 2 elifs, out of 5 total if blocks.
#             Share 3 things you learned on this assignment:
#             1. Learned that using exit() brings up a kill program box in IDLE, while using raise SystemExit properly stops the program.
#             2. When checking if input is neither Y or N use and instead of or. Almost used or.
#             3. Learned that using <= instead of < matters when two test scores have the same value for the lowest grade.

# Retrieve inputs
sNameDP = input("Name of person that we are calculating the grades for: ")
iTest1DP = int(input("Test 1: "))
iTest2DP = int(input("Test 2: "))
iTest3DP = int(input("Test 3: "))
iTest4DP = int(input("Test 4: "))
sDropLowestDP = input("Do you wish to Drop the Lowest Grade Y or N? ")

# Validate inputs
if iTest1DP < 0 or iTest2DP < 0 or iTest3DP < 0 or iTest4DP < 0:
    print("Test scores must be greater than 0")
    raise SystemExit

if sDropLowestDP != "Y" and sDropLowestDP != "N":
    print("Enter Y or N to Drop the Lowest Grade.")
    raise SystemExit

# Drop lowest grade
if sDropLowestDP == "Y":
    iTestCountDP = 3
    if iTest1DP <= iTest2DP and iTest1DP <= iTest3DP and iTest1DP <= iTest4DP:
        iLowestDP = iTest1DP
    elif iTest2DP <= iTest3DP and iTest2DP <= iTest4DP:
        iLowestDP = iTest2DP
    elif iTest3DP <= iTest4DP:
        iLowestDP = iTest3DP
    else:
        iLowestDP = iTest4DP
else:
    iTestCountDP = 4
    iLowestDP = 0

# Calculate average
fAverageDP = (iTest1DP + iTest2DP + iTest3DP + iTest4DP - iLowestDP) / iTestCountDP

# Determine letter grade
if fAverageDP >= 97.0:
    sLetterGradeDP = "A+"
elif fAverageDP >= 94.0:
    sLetterGradeDP = "A"
elif fAverageDP >= 90.0:
    sLetterGradeDP = "A-"
elif fAverageDP >= 87.0:
    sLetterGradeDP = "B+"
elif fAverageDP >= 84.0:
    sLetterGradeDP = "B"
elif fAverageDP >= 80.0:
    sLetterGradeDP = "B-"
elif fAverageDP >= 77.0:
    sLetterGradeDP = "C+"
elif fAverageDP >= 74.0:
    sLetterGradeDP = "C"
elif fAverageDP >= 70.0:
    sLetterGradeDP = "C-"
elif fAverageDP >= 67.0:
    sLetterGradeDP = "D+"
elif fAverageDP >= 64.0:
    sLetterGradeDP = "D"
elif fAverageDP >= 60.0:
    sLetterGradeDP = "D-"
else:
    sLetterGradeDP = "F"

# Display output
print(sNameDP+" test average is: "+format(fAverageDP, ".1f"))
print("Letter Grade for the test is: "+sLetterGradeDP)
