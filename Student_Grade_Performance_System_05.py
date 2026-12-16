print("-----------Result-------------")

name = input("Enter your name: ")

print("------Marks------")
sub1 = int(input("Physics: "))
sub2 = int(input("Chemistry: "))
sub3 = int(input("Maths: "))
sub4 = int(input("English: "))
sub5 = int(input("Computer: "))

total = sub1 + sub2 +sub3 + sub4 +sub5

percentage = total/500 * 100

print(f'Total: {total}/500')
print(f'Percentage: {round(percentage,0)}%')
print(f'Highest: {max(sub1 , sub2 , sub3 , sub4 , sub5)}')
print(f'Lowest: {min (sub1 , sub2 , sub3 , sub4 , sub5)}')

if 90 <= percentage <= 100:
    print("Grade: A+")
elif 80 <= percentage <= 89:
    print("Grade: A")
elif 70 <= percentage <= 79:
    print("Grade: B")
elif 60 <= percentage <= 69:
    print("Grade: C")
elif 40 <= percentage <= 59:
    print("Grade: D")
elif percentage < 40:
    print("Fail")


if percentage > 40 :
    print("Result: Pass")
else:
    print("Result: Fail")
