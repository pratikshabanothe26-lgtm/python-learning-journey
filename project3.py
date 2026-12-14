#project name= electricity bill calculator

units=int(input("enter the how much electricity use:"))
per_unit_charge=int(input("enter the unit charge:"))

total_bill=units*per_unit_charge

print("units consumed is:",units)
print("per unit charge is:",per_unit_charge)
print("total bill:",total_bill)
