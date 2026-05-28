balance = 10000

amount = int(input("Enter withdrawal amount: "))

if amount <= balance:
    if amount % 100 == 0:
        print("Withdrawal Successful")
    else:
        print("Enter amount in multiples of 100")
else:
    print("Insufficient Balance")