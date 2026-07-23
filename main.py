"""
main.py
"""
from bank import Bank
from branch import Branch
from customer import Customer
from account import Account


def main_menu() -> str:
    """
    Displays the account management menu and prompts the user to select an available operation.
    """
    line("Please choose an option:\n\
1. Add a bank\n\
2. Add a branch\n\
3. Add a customer\n\
4. Add an account\n\
5. Exit")


def bank_menu(bank: Bank) -> None:
    """
    Print the menu of bank.
    """
    line("Please choose an option:\n\
1.Add a branch\n\
2.Branches list\n\
3.Find an account\n\
4.Back")
    while True:
        choice = input("Choice: ")
        if choice == "1":
            address = input("Please enter the address: ")
            branch_menu(Branch(address, None))
            print("The branch is added successfully.")
        elif choice == "2":
            for index, branch in enumerate(bank.get_branches(), 1):
                print(f"{index}. {branch.branch_address}")
        elif choice == "3":
            print(bank.find_account(input("Please enter the account ID: ")))
        elif choice == "4":
            main_menu()
            break
        else:
            print("Invalid choice! Please select a valid menu option.")


def branch_menu(branch: Branch) -> None:
    """
    Print the menu of branch.
    """
    line("Please choose an option:\n\
1.Assign employee\n\
2.Employees list\n\
3.Branch info\n\
4.Back")
    while True:
        choice = input("Choice: ")
        if choice == "1":
            branch.add_employee(input("Enter the name: "))
            print("The employee is added successfully.")
        elif choice == "2":
            for index, branch_name in enumerate(branch.employees_list):
                print(f"{index + 1}. {branch_name}")
        elif choice == "3":
            print(branch.get_branch_info())
        elif choice == "4":
            main_menu()
            break
        else:
            print("Invalid choice! Please select a valid menu option.")


def customer_menu(customer: Customer) -> None:
    """
    Print the menu of customer.
    """
    line("Please choose an option:\n\
1.Add account\n\
2.Accounts list\n\
3.Total balance\n\
4.Back")
    while True:
        choice = input("Choice: ")
        if choice == "1":
            customer.add_account()
            print("The account is added successfully.")
        elif choice == "2":
            for index, account in enumerate(customer.get_accounts_list()):
                print(f"{index + 1}. Owner: {account.owner} | Account ID: {account.account_id}")
        elif choice == "3":
            print(f"The total balance is: {customer.get_total_balance()}")
        elif choice == "4":
            main_menu()
            break
        else:
            print("Invalid choice! Please select a valid menu option.")


def account_menu(account: Account) -> None:
    """
    Print the menu of account.
    """
    line("Please choose an option:\n\
1.Deposit\n\
2.Withdray\n\
3.Balance\n\
4.Information\n\
5.Activation\n\
6.Back")
    while True:
        choice = input("Choice: ")
        if choice == "1":
            print(account.deposit(input("Amount: ")))
        elif choice == "2":
            print(account.withdraw(input("Amount: ")))
        elif choice == "3":
            print(account.get_balance())
        elif choice == "4":
            print(account.get_info())
        elif choice == "5":
            print(account.activation(input("Please select the activation(True/False): ")))
        elif choice == "6":
            main_menu()
            break
        else:
            print("Invalid choice! Please select a valid menu option.")


def control() -> None:
    """
    Control the flow.
    """
    main_menu()
    while True:
        option = input("Choice: ")
        if option == "1":
            bank_menu(Bank(input("Please enter the name of bank: ")))
        elif option == "2":
            branch_menu(Branch("Enter your address: "))
        elif option == "3":
            customer_menu(Customer(input("Enter your name: "), input("Enter your national id: ")))
        elif option == "4":
            account_menu(Account("Enter your name: "))
        elif option == "5":
            break
        else:
            print("Invalid choice! Please select a valid menu option.")


def line(text : str) -> str:
    """
    Printing lines.
    """
    print("-" * len(text))
    print(text)
    print("-" * len(text))


if __name__ == "__main__":
    control()
