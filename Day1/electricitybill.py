units=int(input("Enter number of units consumed:"))

if units <= 200:
    bill = units * 0.5
elif units <= 400:
    bill = units * 0.65 + 100
elif  units<=600:
        bill=units*0.80+200
else:
        bill=units*1.25+425
print("The total electricity bill is:",bill)
