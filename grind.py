souls = 0
while True:
    print(f"\nCurrent Souls: {souls}")
    action = input("Type 'fight' or 'leave': ")
    if action == "fight":
        souls = souls + 250
        print("Enemy defeated! +250 souls.")
        if souls >= 1000:
                print("You have enough to Level UP!")
    elif action == "leave":
            print(f"Returning to Majula with {souls} souls.")
            break
    elif action == "rest":
        print("Resting at bornfire... HP restored!")
    else:
            print("Unknown Command! Type 'fight' or 'leave'.")