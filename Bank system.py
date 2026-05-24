def show_balance():

    print(f"Your balance is: {balance:.2f} le ") 


def deposit():

    amount = float(input("Please Enter An Amount To Be Deposit : "))

    if amount < 0:
        print("That Is Not A Valid Amount")
        return 0
    else:
        return amount
           
def withdraw():

    amount = float(input("Please Enter An Amount To Be withdrawt : "))

    if amount > balance :
        print ("Insufficient Funds")
        return 0
    elif amount <= 0 :
        print("amount must be greater than 0 ")
        return 0
    else :
        return amount
        

balance = 0
is_running = True

while is_running:
    print("*****Arab Bank*****")
    print("Welcome To Your Account")
    print("1. Show Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    print("*******************")

    choice = input("Please Choose From (1,2,3,4): ")

    if choice == '1':
        show_balance()
    elif choice == '2':
        balance = balance + deposit ()
    elif choice == '3':
        balance = balance - withdraw ()
    elif choice == '4':
        is_running = False 
    else:
        print("This is not a valid choice")

print("Thank You For Using Our Bank")
