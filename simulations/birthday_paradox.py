import numpy as np

def birthday_paradox(people=23, trials=100000):

    same_birthday = 0
    
    for _ in range(trials):
        #* a room containing n number of people with different birthdays
        birthdays = np.random.randint(1, 366, size=people)

        #* check for any duplicate birthdays
        if len(birthdays) != len(set(birthdays)):
            same_birthday += 1

    # return the probability
    return same_birthday / trials

print(birthday_paradox(23))
        

    
        

    


