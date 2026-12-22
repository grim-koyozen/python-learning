name = input("Enter your name, Beearer of the curse: ")
souls = int(input("How many souls do you have?"))
print(f"\nResting at Majula BONFIRE, {name}...")
if souls >= 1000:
    print("Level Up! Your strenght increases.")
elif souls >= 500:
    print("You can buy a Lifegem from Melentia.")
elif souls == 0:
    print("Zero souls? Straight back to Things Betwixt!")
else:
    print("Not enough souls. Keep grinding!")