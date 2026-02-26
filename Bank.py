balance = 100000

def check_balance():
    print("Your Balance is:", balance)

def deposit():
    global balance
    amount = int(input("Enter Deposit Amount: "))
    if amount > 0:
        balance += amount
        print("Amount Deposited Successfully")
        print("New Balance:", balance)
    else:
        print("Invalid Amount")

def withdraw():
    global balance
    amount = int(input("Enter Withdraw Amount: "))
    if amount <= 0:
        print("Invalid Amount")
    elif amount > balance:
        print("Insufficient Balance")
    else:
        balance -= amount
        print("Please Collect Your Cash")
        print("Remaining Balance:", balance)


print("Welcome To ICICI Bank")

while True:
    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        check_balance()
    elif choice == 2:
        deposit()
    elif choice == 3:
        withdraw()
    elif choice == 4:
        print("Thank You for Visiting ICICI Bank")
        break
    else:
        print("Invalid Choice")


print("Hello")
print("")