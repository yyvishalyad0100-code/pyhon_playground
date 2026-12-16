# Age Eligibility Checker

age = int(input("Enter your age: "))

if age < 13 :
    print("Child")
elif 13 <= age <= 17:
    print("Teen")
elif 18 <= age <= 59:
    print("Adult")
elif age > 59:
    print("Senior Citizen")
    
