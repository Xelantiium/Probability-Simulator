# import libraries
import numpy as np

# import the simulations
from simulations.monty_hall import monty_hall
from simulations.birthday_paradox import birthday_paradox
from simulations.dice_simulation import dice_simulation

# import the plotting
import visualisations.monty_plots as mp
import visualisations.birthday_plots as bp
import visualisations.dice_plots as dp

def main():
    # print and ask for default seed
    print(" ======== SIMULATIONS LAB ======== ")
    print("===================================\n")
    print("It will run in the following order:\n",
          '1. Monty Hall problem\n',
          '2. Birthday Paradox\n',
          '3. Dice Probability\n')

    rng_seed = int(input("Enter the RNG seed (default=1): ").strip() or 1) 

    print("\n1. Monty Hall Simulations\n")

    #* monty hall
    # come up with the the stay rates, switch rates
    stay_rates = []
    switch_rates = []

    # generate trial number values
    trials = np.logspace(1, 5, 100, dtype=int)

    # print the first type of plot - in case there are delays so the user sees it first.
    print('a. Convergence plot. (this may take awhile...)')

    # generate switch and stay data
    for trial_num in trials:
        # stay
        stay = monty_hall(False, trial_num, rng_seed)
        stay_rates.append(stay)

        # switch
        switch = monty_hall(True, trial_num, rng_seed)
        switch_rates.append(switch)

    # plot the current data
    mp.convergence_plot(trials, stay_rates, switch_rates) # convergence

    print('b. Error plot.')
    mp.absolute_error_plot(trials, stay_rates) # error

    # gather the data for the variability plot
    print('c. Variability plot (this may take awhile...)')
    number_of_runs = 1000
    trials_per_run = 10000
    rng = np.random.default_rng(rng_seed)
    rng_seeds = rng.integers(1, 10_000_000, size=number_of_runs)

    switch_rates = []

    for trial_rng_seed in rng_seeds:
        switch_rate = monty_hall(True, trials_per_run, trial_rng_seed)
        switch_rates.append(switch_rate)

    # plot variability results
    mp.variability_plot(switch_rates)

    #* birthday paradox
    print('\n2. Birthday Paradox Simulations\n')
    print('Probability plot (this may take awhile...)')
    # come up with the number of people, trials and the list of probabilities
    max_number_of_people = 60
    trials = 100000
    birthday_probability = []

    # calculates the probabilities from 2 to max number of people
    for p in range(2, max_number_of_people+1):
        prob = birthday_paradox(p, trials, rng_seed)
        birthday_probability.append(prob)

    bp.birthday_plot(max_number_of_people, birthday_probability)

    #* dice probability
    print('\n3. Dice Sum Simulations\n')
    print('Dice Distribution\n')
    # come up with the number of trials for the dice
    trials = 100000

    # get the dice roll probabilities
    sum_probabilities = dice_simulation(trials)

    # plot the data onto a histogram
    dp.dice_sum_distribution(sum_probabilities)

if __name__ == "__main__":
    main()
