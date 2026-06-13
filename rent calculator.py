#RentCalculatorInPython
 
rent=int(input("enter your house/flat rent: "))
food=int(input("enter your food expenses: "))
electricity_spend=int(input("enter your electricity expenses: "))
charge_per_unit=int(input("enter charge per unit: "))
persons=int(input("entrer the number of persons living in hpouse/flat: "))

total_bill= electricity_spend * charge_per_unit
total_rent=(food+rent+total_bill)//persons

print(total_bill)
print(total_rent)
