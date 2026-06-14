import random
player = 0
computer = 0



player = int(input(f"1) ✊\n2) ✋\n3) ✌️\n4) 🦎\n5) 🖖\nPick a number: "))

computer = random.randint(1,5)

if (computer == 1 and player == 2) or (computer == 2 and player == 3) or (computer == 3 and player == 1) or (computer == 4 and player == 1) or (computer == 5 and player == 4) or (computer == 3 and player == 5) or (computer == 5 and player == 3) or (computer == 2 and player == 4) or (computer == 5 and player == 2) or (computer == 1 and player == 5): 
    if player == 1:
        player = "✊"
    elif player == 2:
        player = "✋"
    elif player == 3:
        player = "✌️"
    elif player == 4:
        player = "🦎"
    else:
        player = "🖖"

    if computer == 1:
        computer = "✊"
    elif computer == 2:
        computer = "✋"
    elif computer == 3:
        computer = "✌️"
    elif computer == 4:
        computer = "🦎"
    else:
        computer = "🖖"
    print(f"You choose: {player}")
    print(f"CPU choose: {computer}")
    print("The player won!")
elif (player == 1 and computer == 2) or (player == 2 and computer == 3) or (player == 3 and computer == 1) or (player == 4 and computer == 1) or (player == 5 and computer == 4) or (player == 3 and computer == 5) or (player == 5 and computer == 3) or (player == 2 and computer == 4) or (player == 5 and computer == 2) or (player == 1 and computer == 5): 
    if player == 1:
        player = "✊"
    elif player == 2:
        player = "✋"
    elif player == 3:
        player = "✌️"
    elif player == 4:
        player = "🦎"
    else:
        player = "🖖"

    if computer == 1:
        computer = "✊"
    elif computer == 2:
        computer = "✋"
    elif computer == 3:
        computer = "✌️"
    elif computer == 4:
        computer = "🦎"
    else:
        computer = "🖖"
    print(f"You choose: {player}")
    print(f"CPU choose: {computer}")
    print("The computer won!")
elif (player == 1 and computer == 1) or (player == 2 and computer == 2) or (player == 3 and computer == 3) or (player == 4 and computer == 4) or (player == 5 and computer == 5): 
    if player == 1:
        player = "✊"
    elif player == 2:
        player = "✋"
    elif player == 3:
        player = "✌️"
    elif player == 4:
        player = "🦎"
    else:
        player = "🖖"

    if computer == 1:
        computer = "✊"
    elif computer == 2:
        computer = "✋"
    elif computer == 3:
        computer = "✌️"
    elif computer == 4:
        computer = "🦎"
    else:
        computer = "🖖"
    print(f"You choose: {player}")
    print(f"CPU choose: {computer}")
    print("It's a tie!")
else:
    print("Invalid Operation")