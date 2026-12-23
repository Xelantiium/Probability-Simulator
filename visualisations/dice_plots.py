import matplotlib.pyplot as plt

def dice_sum_distribution(probabilities):
    #* plot of probability changing as the number of people change

    # create the figure
    plt.figure(figsize=(10,8))

    # plot the data using bar
    plt.bar(probabilities.keys(), probabilities.values())

    # label everything
    plt.xticks(range(2,13))
    plt.xlabel("Dice Sum")
    plt.ylabel("Probability")
    plt.title("Two Dice Probability Distribution")

    # show the plot
    plt.grid(alpha = 0.75)

    plt.show()

