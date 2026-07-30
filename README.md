<h1 align="center">🏦 Bank Management System</h1>

<p align="center">
  A simple yet well-structured <strong>Bank Management System</strong> built with <strong>Python</strong> using <strong>Object-Oriented Programming (OOP)</strong>.
  <br>
  This project demonstrates how banking entities such as banks, branches, customers, and accounts interact through a command-line application.
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge\&logo=python)
![OOP](https://img.shields.io/badge/Object%20Oriented-Programming-success?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Educational-green?style=for-the-badge)

</p>

---

## 📖 Overview

Bank Management System is a command-line application developed to demonstrate the fundamentals of **Object-Oriented Programming (OOP)** in Python.

The project models a simplified banking environment where users can create banks, manage branches, register customers, create accounts, perform transactions, and retrieve account information.

Although designed as an educational project, the codebase follows a modular structure that can be extended into a larger banking application.

---

# ✨ Features

### 🏦 Bank Management

* Create banks
* Manage multiple branches
* Search for accounts

### 🏢 Branch Management

* Create branches
* Assign employees
* View branch information
* Display employee list

### 👤 Customer Management

* Register customers
* Generate unique customer IDs
* Create multiple accounts per customer
* Calculate total balance across all accounts

### 💳 Account Management

* Create accounts
* Deposit money
* Withdraw money
* Check current balance
* Activate / Deactivate accounts
* View account details
* Store account creation date

---

# 🏗 Project Architecture

```text
                    +----------------+
                    |     Bank       |
                    +----------------+
                            |
                    has multiple branches
                            |
              +-------------+-------------+
              |                           |
       +-------------+             +-------------+
       |   Branch    |             |   Branch    |
       +-------------+             +-------------+
              |
      manages customers
              |
      +-----------------+
      |    Customer     |
      +-----------------+
              |
      owns multiple accounts
              |
      +-----------------+
      |    Account      |
      +-----------------+
```

---

# 📂 Project Structure

```text
Bank-Management-System/
│
├── account.py        # Account class
├── bank.py           # Bank class
├── branch.py         # Branch class
├── customer.py       # Customer class
├── main.py           # CLI application entry point
├── README.md
├── .gitignore
└── LICENSE
```

---

# 🛠 Built With

* Python 3
* Object-Oriented Programming (OOP)
* Python Standard Library
* Command Line Interface (CLI)

---

# 🚀 Getting Started

## Clone the repository

```bash
git clone https://github.com/your-username/python-bank-management-system.git
```

## Enter the project directory

```bash
cd python-bank-management-system
```

## Run the application

```bash
python main.py
```

---

# 📋 Main Menu

```text
1. Add a bank
2. Add a branch
3. Add a customer
4. Add an account
5. Exit
```

Each menu contains dedicated options for managing the selected entity.

---

# 📚 Class Overview

## 🏦 Bank

Responsible for:

* Managing branches
* Returning branch lists
* Searching accounts

---

## 🏢 Branch

Responsible for:

* Creating branch IDs
* Managing employees
* Displaying branch information

---

## 👤 Customer

Responsible for:

* Customer information
* Multiple bank accounts
* Total balance calculation

---

## 💳 Account

Responsible for:

* Deposits
* Withdrawals
* Balance inquiry
* Account information
* Activation status

---

# 🔄 Workflow

```text
Create a Bank
      │
      ▼
Create a Branch
      │
      ▼
Register Customer
      │
      ▼
Create an Account
      │
      ├─────────────► Deposit
      │
      ├─────────────► Withdraw
      │
      ├─────────────► Balance
      │
      └─────────────► Account Information
```

---

# ⚠ Known Limitations

This project was developed primarily for educational purposes.

Current limitations include:

* No database support
* Data is stored only in memory
* No authentication system
* No account persistence
* Limited input validation
* Account search functionality can be further improved
* No transaction history
* No money transfer between accounts

---

# 🧪 Learning Objectives

This project demonstrates practical implementation of:

* Python programming
* Object-Oriented Programming
* Modular programming
* Class relationships
* Command-line application development
* Basic banking system design

---

# 📄 License

This project is released under the **MIT License**.

Feel free to use, modify, and distribute it for educational purposes.

---

# 👨‍💻 Author
[Mani Lashgari](https://github.com/ManiLashgari)

[Daniyal Iran Mehr (Advisor)](https://github.com/Daniyaliranmehr)

---
