# DEVELOPER'S INFORMATION

# Company Name: Ilm o Irfan Technology

# Developer Name: Muhammad Salman

# Developer Email id: salmanamjad915@gmail.com


# Operating System: Windows 10

# IDE :Visual Studio Code

# Program Name: Python Internship Final Project

# Version: 2022

# Liscence: public_domain_1.0

# Starting Date: 21 Aug 2024

# Ending Date 25 Aug 2024

  # Define the menu as a list of dictionaries, each containing a menu item's name and price
menu = [                            
    {"name": "burger", "price": 8.67},
    {"name": "pizza", "price": 9.56},
    {"name": "pasta", "price": 7.65},
    {"name": "fries", "price": 3.62},
    {"name": "shawarma", "price": 5.55},
    {"name": "biryani", "price": 6.55},
    {"name": "soft drinks", "price": 3.47}
]


orders= {}  # Initialize an empty dictionary to hold orders, where the key is the item name and the value is the quantity


def chooseorder(item_name, quantity): # Function to add or update an order
   
    if item_name in orders:     # If the item is already in the order, increase the quantity
        orders[item_name] += quantity
    
    else:    # Otherwise, add the item to the order with the given quantity
        orders[item_name] = quantity


def vieworder():      # Function to display the current orders
    
    if not orders:    # Check if there are any orders
        print("No orders yet.")
    else:
        print("\nYOUR ORDER:")
        for item, quantity in orders.items(): # Loop through each item in the orders dictionary
            for menu_item in menu: # Find the corresponding menu item to get the price
                if menu_item['name'] == item:
                    # Print the order in a readable format
                    print(f"{quantity} x {menu_item['name']}: ${menu_item['price'] * quantity:.2f}")


def cal_total():      # Function to calculate the total, including tax

    total = 0

    for item, quantity in orders.items():  # Loop through each item in the orders dictionary to calculate the subtotal
        for menu_item in menu:
            if menu_item['name'] == item:
                total += menu_item['price'] * quantity
                break  # Exit the loop once the item is found
    
    tax = total * 0.15   # Calculate tax (15% of the total)
    gtotal = total + tax # Calculate the grand total (total + tax)

    vieworder()          # Display the current orders and the total amounts

    print(f"\nTotal: ${total:.2f}\nTax (15%): ${tax:.2f}\nGrand Total: ${gtotal:.2f}")
    print("Thank You for Choosing Jhonny's Restaurant\n")

def main():              # Main function to drive the program
    print("\nWELCOME TO JHONNY'S RESTAURANT\n")

    M = input("Do you want to view the menu? (yes/no)\n").lower()  # Ask the user if they want to view the menu
    if M == "yes":
        
        for item in menu: # Display the menu items
            print(f"{item['name']}: ${item['price']:.2f}")
    else:
        print("Please Press 0 to exit!")
    
    
    while True:          # Main loop to keep the program running until the user chooses to exit
        print("\n1. Add Order")
        print("2. View Orders")
        print("3. Calculate Total")
        print("0. Exit")

        
        choice = int(input("PLEASE CHOOSE YOUR DESIRED OPTION:\n"))  # Prompt the user to choose an option

        if choice == 1:
           
            while True:    # Loop until a valid menu item is selected
                item_name = input("PLEASE CHOOSE YOUR FAVOURITE ITEM: \n").lower()
                
                if any(menu_item['name'] == item_name for menu_item in menu):  # Check if the item exists in the menu
                    
                    quantity = int(input("Please enter quantity: "))  # Prompt for the quantity and add the order
                    chooseorder(item_name, quantity)
                    break
                else:
                    print("INVALID CHOICE\nPlease Choose Correct Option")

        elif choice == 2:
           vieworder()   # Display the current orders
        elif choice == 3:
            cal_total()  # Calculate and display the total
        elif choice == 0:
            cal_total()  # Calculate total and exit the program
            break
        else:
            print("Wrong Choice, Please Choose the Correct Option\n")

if __name__ == "__main__":    # Only run the main function if this script is being executed directly
    main()