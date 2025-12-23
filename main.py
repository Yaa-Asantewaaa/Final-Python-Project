from models import Bale
from utils import display_bale

bales = []
def add_bale():
    bale_id = input("Enter bale ID:")
    category = input("Enter category:")
    grade = input("Enter grade(First Selection / Grade B):")
    price = float(input("Enter purchase price:"))
    bale = Bale(bale_id, category,grade, price)
    bales.append(bale)
    print("Bale added successfully.")
def sell_bale():
    bale_id = input("Enter bale ID to sell:")
    for bale in bales:
        if bale.bale_id == bale_id:
            bales.remove(bale)
            print(f"Bale {bale_id} sold successfully.")
            return
    print("Bale ID not found.")
def stock_report():
    print(f"\nTotal Stock Remaining: {len(bales)} bales")
    for bale in bales:
        display_bale(bale)
def menu():
    while True:
        print("""KANTAMANTO INVENTORY SYSTEM
            1.Add Bale
            2.Sell Bale
            3.View Stock stock
            4.Exit""")
        choice = input("Choose an option:")
        if choice == '1':
            add_bale()
        elif choice == '2':
            sell_bale()
        elif choice == '3':
            stock_report()
        elif choice == '4':
            print("Exiting the system.")
            break
        else:
            print("Invalid choice. Please try again.")
            menu()