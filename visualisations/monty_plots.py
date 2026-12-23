import matplotlib.pyplot as plt
import numpy as np

def convergence_plot(trials, stay_rates, switch_rates):
    #* this plots demonstrates the convergence between the theoretical probability and the probability obtained in my model.

    # create the figure
    plt.figure(figsize=(10, 6))



    # plot the data
    plt.plot(trials, stay_rates, label="Stay")
    plt.plot(trials, switch_rates, label="Switch")

    # label everything
    plt.xlabel("Number of simulations")
    plt.ylabel("Probabilities of winning")
    plt.title("Monty Hall Convergence Plot")

    # show the line for the predicted probabilities
    plt.axhline(1/3, label="Stay theory", linestyle="--")
    plt.axhline(2/3, label="Switch theory", linestyle="--")

    # show the plot
    plt.grid()
    plt.legend()

    plt.show()

def absolute_error_plot(trials, stay_rates):
    #* error plot to understand how increasing the number simulations affects the accuracy

    #* calculate error
    # write expected probabilities
    expected_stay = 1/3

    # come up with error lists
    stay_error = []

    for i in range(len(trials)):
        # stay
        stay = abs(expected_stay - stay_rates[i])
        stay_error.append(stay)

    #* plot the error

    plt.figure(figsize=(10, 6))

    # plot the data
    plt.plot(trials, stay_error, label="Absolute error")

    # change x and y scales
    plt.xscale("log")
    plt.yscale('log')

    # add the theoretical line of error
    trend = np.sqrt( 2 / (9 * trials)) # this uses the standard error specifically for monty hall
    plt.plot(trials, trend, label='standard error', linestyle='--')

    # label everything
    plt.xlabel("Number of simulations")
    plt.ylabel("The error between theoretical and simulated probability")
    plt.title("Monty Hall Error Plot")

    # show the plot
    plt.grid()
    plt.legend()

    plt.show()

def variability_plot(switch_rates):
    #* this plot checks for the variability in between simulation runs

    # create the figure
    plt.figure(figsize=(10, 6))

    # plot the data using bar
    plt.hist(switch_rates, density=True, bins=22, rwidth=0.9, label="Switch")

    # have the expected value line
    plt.axvline(2/3, linestyle='--', label = 'Expected (2/3)', color="orange")

    # label everything
    plt.title("Monty Hall Variability Plot")
    plt.xlabel("Probability")
    plt.ylabel("Number of Simulations")

    # show the plot
    plt.grid()
    plt.legend()

    plt.show()
