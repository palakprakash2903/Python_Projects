## Inputs we need from the user
# Total Rent
# Total food ordered for snacking 
# Electricity units spend
# Charge per unit
# People living in room/flat

## Output
# Total Amount each person has to pay 

rent=int(input("Enter your hostel/flat rent = "))
food=int(input("Enter the amount of food ordered = "))
electricity_spend=int(input("Enter the total electricity spend = "))
charge_per_unit=int(input("Enter the charge per unit = "))
ppl=int(input("Enter the number of people living in room/flat = "))

total_bill= electricity_spend * charge_per_unit

output=(food + rent + total_bill)//ppl

print("Each person will pay =", output,"Rs")

