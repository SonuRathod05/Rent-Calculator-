## Input we need from user
# Total Rent
# Total food ordered for snacking
# Eletricity Unit Spend 
# Charge per unit

# Person staying in the flat/hostel

## Output
# Total amount to pay 

Rent=float(input("Enter your hostel/flat Rent:"))
Food=float(input("Enter the amount of food odered:"))
Elec_Spend=int(input("Enter Total no of electricty spend :"))
Charge_per_Unit=int(input("Enter The Charge per unit:"))
Person=int(input("Enter the no of person staying in the flat/hostel:"))

Total_bill=Elec_Spend*Charge_per_Unit

output =(Rent+Food+Total_bill)/Person

print("Each person should pay:", output)

