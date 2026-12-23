import matplotlib.pyplot as plt

def birthday_plot(probabilities):
    #* plot of probability changing as the number of people change

    # create the figure
    plt.figure(figsize=(10,8))

    # plot the data using bar
    plt.bar(probabilities.keys(), probabilities.values())

    # label everything
    plt.xticks(2, 13)
    plt.xlabel("Sum")
    plt.ylabel("Probability")
    plt.title("Two Dice Probability Distribution")

    # show the plot
    plt.grid()
    plt.legend()

    plt.show()

