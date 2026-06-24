# PYTHON INTERNSHIP SUMMER 2024
## FINAL PROJECT
### DOCUMENTATION
**DEVELOPER'S INFORMATION**

**Company Name:** Ilm o Irfan Technology

**Developer Name:** Muhammad Salman

**Developer Email id:** salmanamjad915@gmail.com

**Operating System:** Windows 10

**IDE:** Visual Studio Code

**Program Name:** Python Internship Final Project

**Version:** 2022

**Liscence:** public_domain_1.0

**Starting Date:** 21 Aug 2024

**Ending Date:** 25 Aug 2024

## DATA:
# INPUT: 
**NO OF INPUTS:**  Multiple (depending on user actions)
**DATA TYPE(S):**    string, integer
**OUTPUT:**
**NO OF OUTPUTS:** Multiple (depending on user actions)
**DATA TYPE(S):** Float, string
**PROCESSING:** List, dictionary, functions, for loop, while loop, if-elif-else

**FUNCTION PROTOYPE(s):**
1.	Function Name: **chooseorder()**
Return Type: none
No of Parameters: 2
Parameters: item_name, quantity
2.	Function Name: **vieworder()**
Return Type: none
No of Parameters: none
3.	Function Name: **cal_total()**
Return Type: none
No of Parameters: none

## CONDITIONS(IF-ELIF-ELSE)
1.	View Menu Condition:
I.	if M == "yes":
2.	Main Menu Choice Conditions:
I.	if choice == 1:
II.	elif choice == 2:
III.	elif choice == 3:
IV.	elif choice == 0:
3.	Item Existence in Menu Condition:
I.	if any(menu_item['name'] == item_name for menu_item in menu):
4.	Invalid Choice Condition:
I.	Else

## LOOP ATTRIBUTES
**Loop 1: Displaying the Menu**
for item in menu:
print(f"{item['name']}: ${item['price']:.2f}")
•	Loop Counter Variable: item
•	Start Value: First element of the menu` list (implicitly starting at the beginning of the list)
•	End Value: Last element of the menu` list (implicitly ending at the last item of the list)
•	Update: +1 (Implicitly managed by Python's for loop, which advances to the next item in the list)

**Loop 2: Displaying Current Orders**
for item, quantity in orders.items():
    for menu_item in menu:
        if menu_item['name'] == item:
print(f"{quantity} x {menu_item['name']}: ${menu_item['price'] * quantity:.2f}")
Outer Loop:
•	Loop Counter Variable: item, quantity
•	Start Value: First item in the orders` dictionary (implicitly starting at the beginning of the dictionary items)
•	End Value: Last item in the orders` dictionary (implicitly ending at the last item in the dictionary)
•	Update: +1 
Inner Loop:
•	Loop Counter Variable: menu_item
•	Start Value: First element of the menu` list (implicitly starting at the beginning of the list)
•	End Value: Last element of the menu` list (implicitly ending at the last item of the list)
•	Update: +1 

**Loop 3: Calculating Total**
for item, quantity in orders.items():
    for menu_item in menu:
        if menu_item['name'] == item:
            total += menu_item['price'] * quantity
            break  
Outer Loop
•	Loop Counter Variable: item, quantity
•	Start Value: First item in the orders` dictionary (implicitly starting at the beginning of the dictionary items)
•	End Value: Last item in the orders` dictionary (implicitly ending at the last item of the dictionary)
•	Update: +1 
Inner Loop:
•	Loop Counter Variable: menu_item
•	Start Value: First element of the menu` list (implicitly starting at the beginning of the list)
•	End Value: Last element of the menu` list (implicitly ending at the last item of the list)
•	Update: +1

**Loop 4: Validating Menu Item**
while True:
    item_name = input("PLEASE CHOOSE YOUR FAVOURITE ITEM: \n").lower()
    if any(menu_item['name'] == item_name for menu_item in menu):
        quantity = int(input("Please enter quantity: "))
        chooseorder(item_name, quantity)
        break
    else:
        print("INVALID CHOICE\nPlease Choose Correct Option")
•	Loop Counter Variable: (this is a while loop with a conditional check)
•	Start Value: Loop starts executing when the condition while True is true
•	End Value: Loop exits when break is encountered 
•	Update:  the loop continues until a break statement is executed or the loop condition becomes false



## PSEUDO CODE:
1.	Start
2.	Define menu as a list of dictionaries with each dictionary containing 'name' and 'price'
3.	Initialize orders as an empty dictionary
4.	Function chooseorder(item_name, quantity):
I.	If item_name exists in orders:
        		Increment orders[item_name] by quantity
    II.	Else:
            		Set orders[item_name] to quantity
5.	Function vieworder():
I.	If orders is empty:
        		Print "No orders yet."
    II.	 Else:
            		Print "YOUR ORDER:"
6.	For each item, quantity in orders:
            		For each menu_item in menu:
                			If menu_item['name'] equals item:
                    			Print quantity, item, and total price (quantity * menu_item['price'])
                    			Break
7.	Function cal_total():
    I.	Set total to 0
    II.	For each item, quantity in orders:
            		For each menu_item in menu:
                If menu_item['name'] equals item:
                    Add menu_item['price'] * quantity to total
                    Break
    III.	  Set tax to 15% of total
    IV.	Set gtotal to total + tax
    V.	Call vieworder()
    VI.	Print total, tax, and grand total (gtotal)
    VII.	Print "Thank You for Choosing Jhonny's Restaurant"
8.	Function main():
    I.	Print "WELCOME TO JHONNY'S RESTAURANT"
    II.	PROMPT user if they want to view the menu ("yes" or "no")
    III.	If user responds "yes":
        a.	For each item in menu
            Print item['name'] and item['price']
    IV.	   Else:
                Print "Please Press 0 to exit!"
    
    V.	While True:
            Print menu options:
                1. Add Order
                2. View Orders
                3. Calculate Total
                0. Exit
    VI.	Get user choice
    VII.	 If choice == 1:
        a.	While True:
                        PROMPT user for item_name
                        Convert item_name to lowercase
                        If item_name exists in menu:
                            PROMPT user for quantity
                            Call chooseorder(item_name, quantity)
                            Break
    VIII.	Else:
                    	Print "INVALID CHOICE\nPlease Choose Correct Option"
    IX.	Else if choice == 2:
                	Call vieworder()
    X.	Else if choice == 3:
                	Call cal_total()
    XI.	Else if choice == 0:
                	Call cal_total()
                Break
    XII.	Else:
                Print "Wrong Choice, Please Choose the Correct Option"

9.	If script is executed directly:
    		Call main()
10.	END
 
