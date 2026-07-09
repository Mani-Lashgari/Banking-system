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
    print("Please choose an option:\n\
1. Add a bank\n\
2. Add a branch\n\
3. Add a customer\n\
4. Add an account\n\
5. Exit")


def bank_menu(bank) -> None:
    """
    Print the menu of bank.
    """
    print("Please choose an option:\n\
1.Add a branch\n\
2.Branches list\n\
3.Find an account\n\
4.Back")
    while True:
        choice = input("Choice: ")
        if choice == "1":
            bank.add_branch(Branch(input("Please enter the address: "), None))
        elif choice == "2":
            for index, branch in enumerate(bank.get_branches(), 1):
                print(f"{index}. {branch.branch_address}")
        elif choice == "3":
            bank.find_account(input("Please enter the account ID: "))
        elif choice == "4":
            main_menu()
            break
        else:
            print("Invalid choice! Please select a valid menu option.")


def branch_menu(branch) -> None:
    """
    Print the menu of branch.
    """
    print("Please choose an option:\n\
1.Assign employee\n\
2.Back")
    while True:
        choice = input("Choice: ")
        if choice == "1":
            branch.add_employee()
        elif choice == "2":
            main_menu()
            break
        else:
            print("Invalid choice! Please select a valid menu option.")


def customer_menu(customer) -> None:
    """
    Print the menu of customer.
    """
    print("Please choose an option:\n\
1.Add account\n\
2.Accounts list\n\
3.Total balance\n\
4.Back")
    while True:
        choice = input("Choice: ")
        if choice == "1":
            customer.add_account()
        elif choice == "2":
            customer.get_accounts_list()
        elif choice == "3":
            customer.get_total_balance()
        elif choice == "4":
            main_menu()
            break
        else:
            print("Invalid choice! Please select a valid menu option.")


def account_menu(account) -> None:
    """
    Print the menu of account.
    """
    print("Please choose an option:\n\
1.Deposit\n\
2.Withdray\n\
3.Balance\n\
4.Information\n\
5.Activation\n\
6.Back")
    while True:
        choice = input("Choice: ")
        if choice == "1":
            account.deposit(input("Amount: "))
        elif choice == "2":
            account.withdraw(input("Amount: "))
        elif choice == "3":
            account.get_balance()
        elif choice == "4":
            account.get_info()
        elif choice == "5":
            account.activation()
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
            Branch(input("Enter the address: "), None)
            branch_menu()
        elif option == "3":
            Customer(input("Enter your name: "), input("Enter your national id:"), None)
            customer_menu()
        elif option == "4":
            Account()
            account_menu()
        elif option == "5":
            break
        else:
            print("Invalid choice! Please select a valid menu option.")


if __name__ == "__main__":
    control()
