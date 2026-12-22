import numpy as np

def monty_hall(switch=False, trials=100000):
    wins = 0

    for _ in range(trials):
        #* come up with a list of eligible doors
        eligible_doors = [0, 1, 2] # door 0, 1, 2

        #* assign a random prize door and a random choice.
        prize_door = np.random.randint(0, 3)
        door_choice = np.random.randint(0, 3)

        #* open an eligible door (not prize door or chosen door)
        open_door = None
        for i in range(3):
            if i != prize_door and i != door_choice:
                open_door = i

        # remove from the eligible doors list - it is ineligible to be opened now.
        eligible_doors.remove(open_door)

        #* consider if there was no switch (stay) 
        if (switch == False):

            # if its the same, increase count
            if door_choice == prize_door:
                wins += 1
        else: #* consider if there was a switch

            # find the other value in the eligible doors list
            for door in eligible_doors:
                if door_choice != door:
                    door_choice = door
                    break

            # if its the same, increase count
            if door_choice == prize_door:
                wins += 1



    return wins / trials



print(monty_hall(True))