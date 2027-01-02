# name = input (str("enter the name of day"))

# if (name == "Monday"):
#     print("you can't wast your time from monday to saturday")
# elif (name == "wednesday"):
#     print("you can't wast your time from monday to saturday")
# elif (name == "tuesday"):
#     print("you can't wast your time from monday to saturday")
# elif (name == "sunday"):
#     print("you cant play a little bit today")monn

name = input(str("Enter the day of the week: "))

if name == "Monday" or name == "Tuesday" or name == "Wednesday" or name == "Thursday" or name == "Friday" or name == "Saturday":
    print("Focus on your studies! Don't waste your time. Work hard from Monday to Saturday.")

elif name == "Sunday":
    print("It's Sunday! You can relax and enjoy your day a little.")

else:
    print("Invalid day! Please enter a valid day of the week.")