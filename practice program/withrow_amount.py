balance=10000
withdraw=3000


if withdraw <= 0 :
    print("invalide amount")
elif withdraw > balance :
    print("insuficiant balance")
else: 
    balance-=withdraw
    print("withdrawal successful")
    print(f"remaininf balance: {balance}")

withdraw=12000
if withdraw <= 0 :
    print("invalide amount")
elif withdraw >balance :
    print("insuficiant balance")
else: 
    balance-=withdraw

withdraw=0
if withdraw <= 0 :
    print("invalide amount")
elif withdraw >balance :
    print("insuficiant balance")
else: 
    balance-=withdraw


withdraw=500
if withdraw <= 0 :
    print("invalide amount")
elif withdraw >balance :
    print("insuficiant balance")
else: 
    balance-=withdraw
    print("withdrawal successful")
    print(f"remaininf balance: {balance}")

# output------
# withdrawal successful
# remaininf balance: 7000
# insuficiant balance
# invalide amount
# withdrawal successful
# remaininf balance: 6500
