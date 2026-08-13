"""
test_bank_system.py
"""

import unittest

from account import Account
from customer import Customer
from branch import Branch
from bank import Bank


class TestAccount(unittest.TestCase):
    """
    Test Account class
    """
    def setUp(self):
        Account.next_id = "1"
        self.account = Account("Ali")

    def test_deposit(self):
        """
        Test deposit method
        """
        result = self.account.deposit("100")

        self.assertEqual(self.account.balance, 100)
        self.assertIn("Transaction is done successfully", result)

    def test_withdraw(self):
        """
        Test Withdraw method
        """
        self.account.deposit("200")

        result = self.account.withdraw("50")

        self.assertEqual(self.account.balance, 150)
        self.assertIn("Transaction is done successfully", result)

    def test_withdraw_not_enough_balance(self):
        """
        Test withdraw method
        """
        result = self.account.withdraw("100")

        self.assertEqual(result, "ERROR! Not enough balance")

    def test_get_balance(self):
        """
        Test get_balance method
        """
        self.account.deposit("80")

        self.assertEqual(
            self.account.get_balance(),
            "Current balance: 80"
        )

    def test_get_info(self):
        """
        Test get_info method
        """
        info = self.account.get_info()

        self.assertIn("Ali", info)
        self.assertIn("Account ID", info)
        self.assertIn("ACTIVE", info)

    def test_activation(self):
        """
        Test activation method
        """
        result = self.account.activation(False)

        self.assertFalse(self.account.is_active)
        self.assertEqual(
            result,
            "Your account has been successfully deactivated"
        )


class TestCustomer(unittest.TestCase):
    """
    Test Customer class
    """
    def setUp(self):
        Customer.next_id = "1"
        Account.next_id = "1"
        self.customer = Customer("Ali", "1234567890")

    def test_add_account(self):
        """
        Test add_account method
        """
        self.customer.add_account()

        self.assertEqual(len(self.customer.accounts_list), 1)
        self.assertEqual(self.customer.accounts_list[0].owner, "Ali")

    def test_get_accounts_list(self):
        """
        Test get_accounts_list method
        """
        self.customer.add_account()

        accounts = self.customer.get_accounts_list()

        self.assertEqual(len(accounts), 1)

    def test_get_total_balance(self):
        """
        Test get_total_balance method
        """
        self.customer.add_account()
        self.customer.accounts_list[0].deposit("300")

        self.assertEqual(
            self.customer.get_total_balance(),
            "300"
        )


class TestBranch(unittest.TestCase):
    """
    Test Branch class
    """
    def setUp(self):
        Branch.next_id = "1"
        self.branch = Branch("Tehran")

    def test_add_employee(self):
        """
        Test add_employee method
        """
        self.branch.add_employee("Sara")

        self.assertIn("Sara", self.branch.employees_list)

    def test_get_employees_list(self):
        """
        Test get_employees_list method
        """
        self.branch.add_employee("Sara")

        employees = self.branch.get_employees_list()

        self.assertEqual(employees, ["Sara"])

    def test_get_branch_info(self):
        """
        Test get_branch_info method
        """
        info = self.branch.get_branch_info()

        self.assertIn("Branch ID", info)
        self.assertIn("Tehran", info)


class TestBank(unittest.TestCase):
    """
    Test Bank class
    """
    def setUp(self):
        self.bank = Bank("Melli")
        self.branch = Branch("Mashhad")

    def test_add_branch(self):
        """
        Test add_branch method
        """
        self.bank.add_branch(self.branch)

        self.assertEqual(len(self.bank.branches_list), 1)

    def test_get_branches(self):
        """
        Test get branches method
        """
        self.bank.add_branch(self.branch)

        branches = self.bank.get_branches()

        self.assertEqual(branches[0], self.branch)


if __name__ == "__main__":
    unittest.main()
