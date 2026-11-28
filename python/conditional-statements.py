# if 
is_hot = True

if is_hot:
    print("It's a hot day. Drink water!")

# if / else
balance = 500
price = 750
can_buy = balance >= price      # False, because 500 is not >= 750

if can_buy:
    print("You can buy it.")
else:
    print("Not enough balance.")

# if / elif / else 
speed = int(input("Enter your speed (km/h): "))

too_fast = speed > 100
little_fast = speed > 60
is_moving = speed > 0

if too_fast:
    print("Too fast! Fine issued.")
elif little_fast:
    print("Slow down a little.")
elif is_moving:
    print("Safe speed.")
else:
    print("Vehicle is not moving.")

# see the boolean values 
print("too_fast:", too_fast)
print("little_fast:", little_fast)
print("is_moving:", is_moving)