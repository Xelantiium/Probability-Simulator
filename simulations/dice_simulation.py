import numpy as np

def dice_simulation(trials=100000):

    #* dict of all the count for the dice sums
    dice_sums = {}

    for _ in range(trials):
        #* simulate rolling two dice
        rolls = np.random.randint(1, 7, size=2)

        #* increase the count of the sums
        if sum(rolls) in dice_sums:
            dice_sums[sum(rolls)] += 1
        else:
            dice_sums[sum(rolls)] = 1

    #* calculate probabilities and store the values in a dictionary
    probabilities = {} # create the list

    # divide the counts by the trials - the final dictionary will be unorganised
    for sums, counts in dice_sums.items():
        probabilities[sums] = counts / trials

    return probabilities

