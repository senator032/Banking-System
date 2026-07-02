
# Dictionary to store all bank accounts
# Key: account ID, Value: dictionary containing account details
bank = {}

# Function to create a new bank account
def create_account():
    name = input("\nEnter Name: ")
    age =  int(input("Enter Age: "))
    # Generate unique ID based on number of existing accounts
    id = len(bank) + 1

    # Create account object with initial balance of 0 and empty transaction history
    obj = {
        "name": name,
        "age": age,
        "balance": 0.0,
        "history": []
    }
    bank[id] = obj
    print("\nAccount Created Successfully\nYour id is: {}".format(id))

# Function to deposit money into an account
def deposit():
    id = int(input("\nEnter ID: "))

    # Verify account exists
    if id not in bank:
        print("\nWrong ID")
        return

    amount = float(input("Enter Amount: "))
    # Update account balance
    bank[id]["balance"] += amount

    # Record transaction in history
    mes = f'Added {amount}'
    bank[id]["history"].append(mes)

    print('\nAmount Added Successfully\nYour balance is: {}'.format(bank[id]["balance"]))

# Function to withdraw money from an account
def withdraw():
    id = int(input("\nEnter ID: "))

    # Verify account exists
    if id not in bank:
        print("\nWrong ID")
        return

    amount = float(input("Enter Amount: "))

    # Check if sufficient balance is available
    if bank[id]['balance'] < amount:
        print("\nYou don't have enough balance")
    else:
        # Record withdrawal transaction and update balance
        mes = f'Withdrawn {amount}'
        bank[id]["history"].append(mes)
        bank[id]["balance"] -= amount
        print("Balance withdrawn successfully")

    print(f"Current balance is :${bank[id]['balance']}")

# Function to check account balance
def balance():
    id = int(input("\nEnter ID: "))

    # Verify account exists
    if id not in bank:
        print("\nWrong ID")
        return
    print('\nCurrent balance is: {}'.format(bank[id]['balance']))

# Function to transfer money between two accounts
def transfer():
    # Get sender ID
    id1 = int(input("\nEnter your ID: "))
    if id1 not in bank:
        print("\nWrong ID")
        return

    # Get receiver ID
    id2 = int(input("\nEnter receiver ID: "))
    if id2 not in bank:
        print("\nWrong ID")

    amount = float(input("Enter Amount to be transferred: "))

    # Verify sufficient balance exists
    if amount > bank[id1]['balance']:
        print("\nYou don't have enough balance")
    else:
        # Deduct from sender and add to receiver
        bank[id1]['balance'] -= amount
        bank[id2]['balance'] += amount

        print("Balance transferred successfully")
        # Record transaction for both sender and receiver
        mes1 = f'{amount} ---> {bank[id2]['name']}'
        bank[id1]['history'].append(mes1)

        mes2 = f'{bank[id1]['name']} ---> {amount}'
        bank[id2]['history'].append(mes2)

    print(f"Current balance is: {bank[id1]['balance']}")

# Function to display transaction history for an account
def transfer_history():
    id = int(input("\nEnter ID: "))

    # Verify account exists
    if id not in bank:
        print("\nWrong ID")
        return
    # Display all transactions for the account
    history = bank[id]['history']
    for i in history:
        print(i)

# Main program entry point
if __name__ == '__main__':
    print("\nWelcome to Banking System\n")

    # Main menu loop - runs until user chooses to exit
    while True:
        print('\n1: Create Account', '2: Deposit', '3: Withdraw', '4: Balance', '5: Transfer', '6: Transfer History',
              '7: Exit', sep='\n')
        choice = int(input("\nEnter your choice: "))

        # Route to appropriate function based on user choice
        match choice:
            case 1:
                create_account()
            case 2:
                deposit()
            case 3:
                withdraw()
            case 4:
                balance()
            case 5:
                transfer()
            case 6:
                transfer_history()
            case 7:
                # Exit the application
                break
            case _:
                print('Invalid Choice')
