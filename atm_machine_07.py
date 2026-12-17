print("------------ATM-------------")
balence = 10000
transaction = input("Enter transaction (deposit/withdraw/check): ")

if transaction == "deposit":
    amount = float(input("Enter amount: "))
    updated_amount = balence + amount
    print("Money deposited successfully!")
    print(f'Updated balance: ₹{updated_amount}')
elif transaction == "withdraw":
    amount = float(input("Enter amount: "))
    updated_amount = balence - amount
    print("Withdrawal successful!")
    print(f'Updated balance: ₹{updated_amount}')
    if amount > balence:
        print("Insufficient balance!")
elif transaction == "check":
    print(f'Your current balance is ₹{balence}')
    

