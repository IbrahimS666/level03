print("GOVERNMENT OF TAMILNADU")
print("electricity board")
print("-----------------")
print("bill recipt")
print("-----------------")
eb=int(input("Enter the eb"))
name=input("Enter the name")
pu=int(input("Enter the pu"))
cu=int(input("Enter the cu"))
unit=cu-pu
print("unit consumed:",unit)
if(unit>=1000):
     amount=unit*100
     print("amount to be paid:",amount)
elif(unit>=500):
     amount=unit*5
     print("amount to be paid:",amount)
elif(unit>=100):
    amount=unit*2
    print("amount to be paid:",amount)
else:
    print("amount to be paid:",nil)
    

