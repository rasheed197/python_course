# Python Slot Machine

import random
import time

def spin_row():
    symbols = ('🍒', '🍉', '🍈', '🔔', '⭐')
    
    return [random.choice(symbols) for _ in range(3)]
     

def print_row(row):
    print("*************")
    print(' | '.join(row))
    print("*************")

def get_payout(row, bet):
    if row[0] == row[1] == row[2]: # if all item in the list are the same
        match row[0]:
            case '🍒':
                return bet * 3
            case '🍉':
                return bet * 4
            case '🍈':
                return bet * 5
            case '🔔':
                return bet * 6
            case '⭐':
                return bet * 7
    return 0
        

def main():
    balance = 100
    
    print("***********************")
    print("Welcome to Python Slots")
    print("Symbols: 🍒 🍉 🍈 🔔 ⭐")
    print("***********************")
    
    while balance > 0: 
        print(f"Current balance: ${balance}")
        
        bet = input("Place your bet amount: ")
        
        if not bet.isdigit():
            print("Please enter a valid number")
            continue
        
        bet = int(bet)
        
        if bet > balance:
            print("Insufficient funds")
            continue
        
        if bet <= 0:
            print("Bet must be greater than 0")
            continue
        
        balance -= bet
        
        row = spin_row()
        print("spinning...\n")
        # time.sleep(2)
        
        print_row(row)
        payout = get_payout(row, bet)
        
        if payout > 0:
            print(f"You won ${payout}")
        else:
            print("Sorry you lost this round")
        
        balance += payout
        
        play_again = input("Do you want to spin again? (Y/N): ").upper()

        if play_again != "Y":
            break
        
    print("******************************************")
    print(f"Game over your final balance is ${balance}")
    print("******************************************")
        
if __name__ == '__main__':
    main()
