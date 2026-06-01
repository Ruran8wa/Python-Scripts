import time

def atm_machine():
    balance = 0
    print("Please enter your atm card..")
    while True:
        print("Enter pin")
        pin = input()
        if pin == "1234":
            print("Pin Verified")
            break
        else:
            print("Please Enter a valid pin")

    while True:
        time.sleep(1)
        print("1:Balance \n2:Withdraw \n3:Deposit \n4:Exit")
        choice = input("Pick your option: ")
        if choice == "1":
            print(f"Your balance is {balance}")
        elif choice == "2":
            amount = input("Enter amount: ")
            if balance == 0:
                print("Insufficient balance")
            else:
                balance -= int(amount)
                print(f"Withdrawn successfully, Your new balance is  {balance}")
        elif choice == "3":
            amount = input("Enter amount: ")
            balance += int(amount)
            print(f"Deposited successfully, Your new balance is {balance}")
        else:
            print("Thank you for using our service")
            time.sleep(1)
            print("Please take your card")
            time.sleep(1)
            break


if __name__ == "__main__":
    atm_machine()

