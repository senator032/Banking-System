import json
import  os
from datetime import  datetime as dt

# File-based storage for accounts: each account is saved as data/<id>.json
# Account JSON fields: name, age, password, balance, history, created_at


def create_data_base():
    if not os.path.exists('data'):
        os.mkdir('data')

def get_time():
    return dt.now().strftime('%A, %d %B %Y, %I:%M:%S %p')

def validate_id():
    ID = input("\nEnter ID: ")

    while not os.path.exists(f'data/{ID}.json'):
        print("ID doesn't exists\nPlease enter a valid ID")
        ID = input("\nEnter ID: ")

    return ID

def take_valid_input(word, datatype):
    while True:
        try:
            if type(datatype) == type(5):
                val = int(input(f"\nEnter {word}: "))
            else:
                val = float(input(f"\nEnter {word}: "))
        except:
            print(f"\nInvalid {word}")
        else:
            break

    return val

def get_password(ID):
    if not os.path.exists(f'data/{ID}.json'):
        password = input("\nEnter new password: ")
        return password
    else:
        data = load_data(ID)
        password = input("\nEnter password: ")
        attempt = 1
        while password != data["password"] and attempt < 4:
            print("Incorrect password")
            password = input("\nEnter password: ")
            attempt += 1

    return True if attempt <= 4 else False

def load_data(ID):
    with open(f'data/{ID}.json', 'r') as file:
        data = json.load(file)
    return data

def dump_data(ID, data):
    with open(f'data/{ID}.json', 'w') as file:
        json.dump(data, file, indent=4)

# Create a new bank account and save it as a JSON file under data/
def create_account():
    name = input("\nEnter Name: ")
    age = take_valid_input("age", 1)

    # Generate unique ID based on number of existing accounts
    ID = len(os.listdir('data')) + 1

    # Create account object with initial balance of 0 and empty transaction history
    time = get_time()
    data = {
        "name": name,
        "age": age,
        "password" : get_password(ID),
        "balance": 0.0,
        "history": [],
        "created_at": time
    }

    dump_data(ID, data)

    print(f"\nAccount Created Successfully\nYour ID is: {ID}")
    print(f"Your current balance is: {0.00}")

# Add funds to an account and append the transaction to its history
def deposit(ID):
    amount = take_valid_input("amount", 5.0)

    data = load_data(ID)
    # Update account balance
    data["balance"] += amount

    # Record transaction in history
    time = get_time()
    mes = f'Added {amount} at {time}'
    data["history"].append(mes)

    dump_data(ID, data)

    print('\nAmount Added Successfully\nYour balance is: {}'.format(data["balance"]))

# Withdraw funds if sufficient balance exists and record the transaction
def withdraw(ID):
    amount = take_valid_input("amount", 5.0)

    data = load_data(ID)
    # Check if sufficient balance is available
    if data["balance"] < amount:
        print("\nYou don't have enough balance")
    else:
        # Record withdrawal transaction and update balance
        time = get_time()
        mes = f'Withdrawn {amount} at {time}'

        data["history"].append(mes)
        data["balance"] -= amount

        dump_data(ID, data)
        print("Balance withdrawn successfully")

    print(f"Current balance is :{data['balance']}")

# Display the account's current balance
def balance(ID):
    data = load_data(ID)
    print('\nCurrent balance is: {}'.format(data['balance']))

# Transfer funds from one account to another and log transactions for both accounts
def transfer(id1):

    # Get receiver ID
    print("\nReceiver's ID")
    id2 = validate_id()

    if id1 == id2:
        print("\nBoth are same ID")
        return

    amount = take_valid_input("amount", 5.0)
    data1 = load_data(id1)
    data2 = load_data(id2)

    # Verify sufficient balance exists
    if amount > data1['balance']:
        print("\nYou don't have enough balance")
    else:
        # Deduct from sender and add to receiver
        data1['balance'] -= amount
        data2['balance'] += amount

        # Update both accounts
        dump_data(id1, data1)
        dump_data(id2, data2)

        print("Balance transferred successfully")
        # Record transaction for both sender and receiver
        time = get_time()
        mes1 = f'{amount} transferred to {data2["name"]} at {time}'
        data1["history"].append(mes1)

        mes2 = f'{data1["name"]} transferred you {amount} at {time}'
        data2["history"].append(mes2)

        dump_data(id1, data1)
        dump_data(id2, data2)

    print(f"Current balance is: {data1['balance']}")

# Print the transaction history for the given account
def transfer_history(ID):

    # Display all transactions for the account
    data = load_data(ID)
    history = data['history']
    for i in history:
        print(i)

# Program entry: initialize storage and present the main menu loop
if __name__ == '__main__':
    create_data_base()
    print("\nWelcome to Banking System\n")

    # Main menu loop - runs until user chooses to exit
    while True:
        print('\n1: Create Account', '2: Already have an account', '3: Exit', sep='\n')
        choice1 = take_valid_input('choice', 5)

        # Route to appropriate function based on user choice
        match choice1:
            case 1:
                create_account()
            case 2:
                ID = validate_id()
                password = get_password(ID)

                if password:
                    while True:
                        print('\n1: Deposit', '2: Withdraw', '3: Balance', '4: Transfer',
                              '5: Transfer History',
                              '6: Exit', sep='\n')
                        choice2 = take_valid_input('choice', 5)

                        # Route to appropriate function based on user choice
                        match choice2:
                            case 1:
                                deposit(ID)
                            case 2:
                                withdraw(ID)
                            case 3:
                                balance(ID)
                            case 4:
                                transfer(ID)
                            case 5:
                                transfer_history(ID)
                            case 6:
                                # Exit the application
                                break
                            case _:
                                print('Invalid Choice')
            case 3:
                # Exit the application
                break
            case _:
                print('Invalid Choice')
