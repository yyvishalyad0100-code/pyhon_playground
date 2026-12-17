total_unit = float(input("Enter Consumed Electercity Units: "))

if total_unit <= 100:
    bill = total_unit * 5
    print(f'Total bill: ₹{bill}')
elif 100 <= total_unit <= 200:
    bill = (total_unit - 100) * 7
    print(f'Total bill: ₹{100*5 + bill}')
elif total_unit > 200:
    bill = (total_unit - 200) * 10
    print(f'Total bill: ₹{100*5 + 100*7 + bill}')



