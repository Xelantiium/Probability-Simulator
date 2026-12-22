import matplotlib.pyplot as plt
import numpy as np

def convergence_plot(trials, stay_rates, switch_rates):
    # create the figure
    plt.figure(figsize=(10, 6))

    # plot the data
    plt.plot(trials, stay_rates, label="Stay")
    plt.plot(trials, switch_rates, label="Switch")

    # Label everything
    plt.xlabel("Number of simulations")
    plt.ylabel("Probabilities of winning")
    plt.title("Monty Hall Probability")

    # Show the line for the predicted probabilities
    plt.axhline(1/3, label="Stay theory", linestyle="--")
    plt.axhline(2/3, label="Switch theory", linestyle="--")

    # Show the plot
    plt.grid()
    plt.legend()

    plt.show()

def absolute_error_plot(trials, stay_rates, switch_rates):
    #* error plot to understand how increasing the number simulations affects the accuracy

    #* calculate error
    # write expected probabilities
    expected_stay = 1/3
    expected_switch = 2/3

    # come up with error lists
    stay_error = []
    switch_error = []

    for i in range(len(trials)):
        # stay
        stay = abs(expected_stay - stay_rates[i])
        stay_error.append(stay)

        # switch
        switch = abs(expected_switch - switch_rates[i])
        switch_error.append(switch)

    #* plot the error

    plt.figure(figsize=(10, 6))

    # plot the data
    plt.plot(trials, stay_error, label="Stay Error")
    plt.plot(trials, switch_error, label="Switch Error")

    # change x and y scales
    plt.xscale("log")
    plt.yscale('log')

    # add a trendline
    trend = 1 / np.sqrt(trials)
    plt.plot(trials, trend, label='1/sqrt(trials)', linestyle='--')

    # Label everything
    plt.xlabel("Number of simulations")
    plt.ylabel("The error between theoretical and simulated probability")
    plt.title("Monty Hall Error Plot")

    # Show the plot
    plt.grid()
    plt.legend()

    plt.show()
