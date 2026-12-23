import matplotlib.pyplot as plt

def birthday_plot(people, probability):
    #* plot of probability changing as the number of people change

    # create the figure
    plt.figure(figsize=(10,8))

    # plot the data
    plt.plot(range(2, people+1), probability, label="Probability of a Shared Birthday")

    # trendlines for the 50% line and the expected >50% line (23 people)
    plt.axhline(0.5, linestyle='--', color='orange', label="0.5 (50%) line")
    plt.axvline(23, linestyle='--', color='red', label='23 people -> 0.5 (50%) or more')

    # label everything
    plt.xlabel("Number of people")
    plt.ylabel("Probability")
    plt.title("Birthday Paradox Probability Plot")

    # show the plot
    plt.grid()
    plt.legend()

    plt.show()

