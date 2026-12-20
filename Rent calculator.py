##input we need from the user
#total rent
#total food ordered 
#Electricity  units spend
#charge per unit of electricity
#person living in room/flat

rent=int(input("Enter your hostel/flat rent="))
food=int(input("Enter the total food orderd="))
Electricity_spend=int(input("enter the total electricity units spend="))
Charge_per_unit=int(input("Enter the charge per unit of electricity="))
persons=int(input("Enter the persons living in the Hostel/flat="))

total_bill=Electricity_spend*Charge_per_unit

Output=(food+rent+total_bill)/persons

print("The total amount to be paid to each person is=",Output)
