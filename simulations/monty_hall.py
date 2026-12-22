import numpy as np

def monty_hall(switch=False, trials=100000):
    wins = 0

    for _ in range(trials):
        #* assign a random prize door and a random choice.
        prize_door = np.random.randint(0, 3)
        door_choice = np.random.randint(0, 3)

        #* open a door (not prize door or chosen door)
        opened_door = [
            door
            for door in range(3)
            if door != prize_door and door != door_choice
        ]


        #* consider if there was no switch (stay) 
        if (switch == False):

            # if its the same, increase count
            if door_choice == prize_door:
                wins += 1
        else: #* consider if there was a switch

            # choose a door that isn't the original chosen door or the opened door
            door_choice = [
                door
                for door in range(3)
                if door != door_choice and door != opened_door[0]
            ]
            
            # if its the same, increase count
            if door_choice[0] == prize_door:
                wins += 1



    return wins / trials
