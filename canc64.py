p = input("Enter first number:")
q = input("Enter Second number:")
print("For addition --------- Type 1")
print("For subtraction ----- Type 2")
print("For multiplication --- Type 3")
print("For division, -------- Type 4")
print("For exponential, ----- Type 5")

r = input("Type here:")

p = float(p)
q = float(q)
if r == '1':
    print(p + q)

elif r == '2':
    print(p - q)

elif r == '3':
    print(p * q)

elif r == '4':
    print(p / q)

elif r == '5':
    print(p ** q)

else:
    print("Please type between 1 to 5 only.")
