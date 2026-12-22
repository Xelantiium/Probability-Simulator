# import libraries
import numpy as np

# import the simulations
from simulations.monty_hall import monty_hall
from simulations.birthday_paradox import birthday_paradox
from simulations.dice_simulation import dice_simulation

# import the plotting
import visualisations.monty_plots as mp

def main():
    # print and ask for default seed
    print("SIMULATIONS LAB")
    print("===================\n\n")

    rng_seed = int(input("Enter the RNG seed (default=1): ").strip() or 1) 

    #* monty hall
    # come up with the the trial numbers, stay rates and switch rates
    trials = []
    stay_rates = []
    switch_rates = []

    # generate trial number values
    trials = np.logspace(1, 5, 100, dtype=int)

    # generate switch and stay data
    for trial_num in trials:
        # stay
        stay = monty_hall(False, trial_num, rng_seed)
        stay_rates.append(stay)

        # switch
        switch = monty_hall(True, trial_num, rng_seed)
        switch_rates.append(switch)

    # plot the data
    mp.convergence_plot(trials, stay_rates, switch_rates)
    mp.absolute_error_plot(trials, stay_rates, switch_rates)


    #* dice probability
    # come up with the number of trials
    trials = pow(10, 6)

    

if __name__ == "__main__":
    main()
