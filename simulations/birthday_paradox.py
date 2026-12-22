import numpy as np

def birthday_paradox(people=23, trials=100000, trial_seed=1):

    same_birthday = 0
    # set up rng
    rng = np.random.default_rng(trial_seed)
    for _ in range(trials):
        
        #* a room containing n number of people with different birthdays
        birthdays = rng.integers(0, 366, size=people)

        #* check for any duplicate birthdays
        if len(birthdays) != len(set(birthdays)):
            same_birthday += 1

    # return the probability
    return same_birthday / trials

        

    
        

    


