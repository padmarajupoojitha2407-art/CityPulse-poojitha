#for loop 
prices = [60, 30, 40, 70]
total = 0

for price in prices:
    print("Item price:", price)
    total += price

print("Total bill:", total)


#while loop
battery = 70

while battery < 100:
    battery += 10
    print("Charging...", battery, "%")

print("Battery full!")