name = str(input("Enter student name: "))

sub1 = int(input("Enter Physics marks: "))
sub2 = int(input("Eneter Chemistry marks: "))
sub3 = int(input("Enter Maths marks: "))
sub4 = int(input("Enter English marks: "))
sub5 = int(input("Enter Computer marks: "))
total = sub1 + sub2 + sub3 + sub4 +  + sub5
print("---------RESULT-----------")

print(f'Name:{name}')
print(f'Total:{total}/500')
print(f'Percentage:{round(total/500 * 100)}%')
print(f'Highest Marks:{max(sub1 , sub2 , sub3 , sub4 , sub4 , sub5)}')
print(f'Lowest Marks:{min(sub1 , sub2 , sub3 , sub4 , sub4 , sub5)}')
print(f'Difference:{max(sub1 , sub2 , sub3 , sub4 , sub4 , sub5) - min(sub1 , sub2 , sub3 , sub4 , sub4 , sub5)}')
