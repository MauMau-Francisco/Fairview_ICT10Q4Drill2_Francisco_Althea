from pyscript import display,document
import numpy as np
import matplotlib.pyplot as plt  # plt is a common alias

def graph(e):
    document.getElementById('output').innerHTML = " "

    days = np.array(['Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat', 'Sun']) #days
    screen_time = np.array([10, 4, 8, 6, 11, 6, 24]) #example only
    graph1 = plt.plot(days, screen_time)
    plt.show(graph1)
    plt.title("Screen time per day")
    plt.xlabel("Days")
    plt.ylabel("Hours")