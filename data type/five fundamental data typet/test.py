a=10
b=10.3
c="vidhi"
d=True
e=None

print(f"10 type: {a}")
print(f"10.3 type: {b}")
print(f"vidhi type: {c}")
print(f"True type: {d}")
print(f"None type: {e}")

print()
print()

print(" lets see how + oprates on different type of values")
print(True+True)
print(False+True)
print(False+False)

print(10+10.4)
# print(10+"10")
# will throw error like
# Traceback (most recent call last):
# File "d:\PY_PRACTICE\data type\five fundamental data typet\test.py", line 22, in <module>
# print(10+"10")
#           ~~^~~~~
# TypeError: unsupported operand type(s) for +: 'int' and 'str'
print("10"+"10")

print()
print()
print("explisit type casting ")

x="10";
y=21.2
print(int("10")+1)
print(int(y))
print(type(str(y)))
print(float(x))

# 10 type: 10
# 10.3 type: 10.3
# vidhi type: vidhi
# True type: True
# None type: None


#  lets see how + oprates on different type of values
# 2
# 1
# 0
# 20.4
# 1010


# explisit type casting 
# 11
# 21
# <class 'str'>
# 10.0