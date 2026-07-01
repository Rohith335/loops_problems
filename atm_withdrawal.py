# 07. Simulate an ATM Withdrawal with initial balance = 1000 and deduct amounts [100, 200, 150] using a loop
balance = 1000
amounts = [100, 200, 150]
for amount in amounts:
    if balance >= amount:
        balance -= amount
        print(f"Withdraw {amount}. New balance: {balance}")
    else:
        print(f"Insufficient funds to withdraw {amount}. Current balance: {balance}")