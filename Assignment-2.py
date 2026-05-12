# For Assignment - 2

import os

class MiniBank:
    def __init__(self):
        self.filename = "user_data.txt"
        if not os.path.exists(self.filename):
            with open(self.filename, "w") as f:
                pass

    def firstOption(self):
        try:
            print("\n1. Login\n2. Register\n3. Exit")
            option = int(input("Choice: "))
            if option == 1:
                self.login()
            elif option == 2:
                self.register()
            elif option == 3:
                exit()
        except ValueError:
            print("Please enter a number!")

    def get_all_users(self):
        users = {}
        with open(self.filename, "r") as f:
            for line in f:
                if line.strip():
                    # line format: username,passcode,amount
                    parts = line.strip().split(",")
                    users[parts[0]] = {"passcode": int(parts[1]), "amount": int(parts[2])}
        return users

    def save_all_users(self, users):
        with open(self.filename, "w") as f:
            for username, data in users.items():
                f.write(f"{username},{data['passcode']},{data['amount']}\n")

    def register(self):
        print("\n--- Register Section ---")
        username = input("Enter username: ")
        
        users = self.get_all_users()
        if username in users:
            print("Username already exists!")
            return

        try:
            amount = int(input("Enter initial amount: "))
            pass1 = int(input("Enter passcode: "))
            pass2 = int(input("Confirm passcode: "))

            if pass1 == pass2:
                with open(self.filename, "a") as f:
                    f.write(f"{username},{pass1},{amount}\n")
                print("Registration Successful!")
            else:
                print("Passcodes do not match!")
        except ValueError:
            print("Invalid Input! Use numbers for amount/passcode.")

    def login(self):
        print("\n--- Login Section ---")
        username = input("Username: ")
        try:
            passcode = int(input("Passcode: "))
            users = self.get_all_users()

            if username in users and users[username]["passcode"] == passcode:
                print(f"\nWelcome {username}!")
                self.menu(username)
            else:
                print("Invalid Username or Passcode!")
        except ValueError:
            print("Passcode must be a number.")

    def menu(self, login_user):
        while True:
            users = self.get_all_users() 
            current_balance = users[login_user]["amount"]
            
            print(f"\nUser: {login_user} | Balance: {current_balance}")
            print("1. Transfer\n2. Withdraw\n3. Update Info\n4. Logout")
            
            try:
                choice = int(input("Choice: "))
                
                if choice == 1: # Transfer
                    to_user = input("Enter recipient username: ")
                    if to_user in users and to_user != login_user:
                        amount = int(input(f"Amount to transfer to {to_user}: "))
                        if amount <= current_balance:
                            users[login_user]["amount"] -= amount
                            users[to_user]["amount"] += amount
                            self.save_all_users(users) 
                            print("Transfer successful!")
                        else:
                            print("Insufficient balance!")
                    else:
                        print("User not found!")

                elif choice == 2: # Withdraw
                    amount = int(input("Enter amount to withdraw: "))
                    if amount <= current_balance:
                        users[login_user]["amount"] -= amount
                        self.save_all_users(users)
                        print("Withdrawal successful!")
                    else:
                        print("Insufficient balance!")

                elif choice == 3: # Update Info
                    new_pass = int(input("Enter new passcode: "))
                    users[login_user]["passcode"] = new_pass
                    self.save_all_users(users)
                    print("Update successful!")

                elif choice == 4:
                    break
            except ValueError:
                print("Please enter a valid number.")

if __name__ == "__main__":
    bank = MiniBank()
    while True:
        bank.firstOption()