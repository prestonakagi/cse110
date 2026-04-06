# Meal price calculator
# For creativity, added drinks, appetizers, 
# how much to pay in different states with different sales taxes, and how much change after the same payment in basic requirements.


price_child = float(input("What is the price of a child's meal? "))
price_adult = float(input("What is the price of an adult's meal? "))
# child's meal includes drink, but adult's does not.
price_drink_adult = float(input("What is the price of an adult's drink? "))
price_appetizer = float(input("What is the price of an appetizer? "))
children = int(input("How many children are there? "))
adults = int(input("How many adults are there? "))
drinks = int(input("How many adult drinks are there? "))
appetizers = int(input("How many appetizers are there? "))

subtotal = (children * price_child) + (adults * price_adult) + (drinks * price_appetizer) + (appetizers * price_appetizer)
print(f"\nSubtotal: ${subtotal:.2f}")

sales_tax_percent = float(input("\nWhat is the sales tax rate (percent number)? "))
sales_tax_pay = subtotal * (sales_tax_percent / 100)
print(f"Sales Tax to pay: ${sales_tax_pay:.2f}")
total = subtotal + sales_tax_pay
print(f"Total: ${total:.2f}")

payment = float(input("\nWhat is the payment amount? "))
change = payment - total
print(f"Change: ${change:.2f}")

# calculate sales tax, total, and change for same meal in 4 different states.
# input 4 different states' sales tax and put in list to calculate quicker.
# maybe make list of states and use in print statements.
states_list = ["California", "Texas", "Florida", "New York"]
ca_sales_tax_percent = float(input(f"\nWhat is the {states_list[0]} sales tax rate (percent number)? "))
tx_sales_tax_percent = float(input(f"What is the {states_list[1]} sales tax rate (percent number)? "))
fl_sales_tax_percent = float(input(f"What is the {states_list[2]} sales tax rate (percent number)? "))
ny_sales_tax_percent = float(input(f"What is the {states_list[3]} sales tax rate (percent number)? "))
# those 4 state sales tax (ca, tx, fl, ny): 7.25, 6.25, 6, 4 (9-20-24) 
sales_tax_list = [ca_sales_tax_percent, tx_sales_tax_percent, fl_sales_tax_percent, ny_sales_tax_percent]
state_tax_pay = []
for tax in sales_tax_list:
    tax_pay = subtotal * (tax / 100)
    state_tax_pay.append(tax_pay)
print(f"{states_list[0]} sales tax to pay: ${state_tax_pay[0]:.2f}")
print(f"{states_list[1]} sales tax to pay: ${state_tax_pay[1]:.2f}")
print(f"{states_list[2]} sales tax to pay: ${state_tax_pay[2]:.2f}")
print(f"{states_list[3]} sales tax to pay: ${state_tax_pay[3]:.2f}")

state_total = []
for tax_pay in state_tax_pay:
    each_total = subtotal + tax_pay
    state_total.append(each_total)
print(f"\n{states_list[0]} Total: ${state_total[0]:.2f}")
print(f"{states_list[1]} Total: ${state_total[1]:.2f}")
print(f"{states_list[2]} Total: ${state_total[2]:.2f}")
print(f"{states_list[3]} Total: ${state_total[3]:.2f}")

# calculate change in each state for same payment as in base requirements above.
print(f"\nHow far will ${payment:.2f} go to pay for this meal in each state?")
state_change = []
for total_to_pay in state_total:
    each_change = payment - total_to_pay
    state_change.append(each_change)
print(f"\n{states_list[0]} Change: ${state_change[0]:.2f}")
print(f"{states_list[1]} Change: ${state_change[1]:.2f}")
print(f"{states_list[2]} Change: ${state_change[2]:.2f}")
print(f"{states_list[3]} Change: ${state_change[3]:.2f}")
