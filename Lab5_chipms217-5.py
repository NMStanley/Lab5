sticks = 13
min_take = 1
max_take = 4
current_player = 1

print("Welcome to Pick Up Sticks.\n")
print(f"Each player takes turns picking up from {min_take}")
print(f"to {max_take} sticks from a pile of {sticks} sticks.")
print("Whoever picks up the last stick wins.\n")

while sticks > 0:
    print(f"\nThere are {sticks} stick(s) left.\n")
    print(f"Player {current_player}")
    
    
    while True:
        try:
            take = int(input("- How many sticks will you take? "))
            if take < min_take:
                print(f"Too low. You must take at least {min_take} stick(s).")
            elif take > max_take:
                print(f"Too high. You can take at most {max_take} stick(s).")
            elif take > sticks:
                print(f"Too high. There are only {sticks} stick(s) left.")
            else:
                break  
        except ValueError:
            print("Invalid input. Please enter a number.")
    sticks -= take
    
    if sticks == 0:
        print(f"\nPlayer {current_player} wins!")
        break
    
    if current_player == 1:
        current_player = 2
    else:
        current_player = 1
input("\nPress the enter key to exit.")