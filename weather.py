#plotting a line graph of weather data from the past week
import matplotlib.pyplot as plt
import numpy as np
temperatures = [91,93,96,89,90,91,87,84]
temperatures_array = np.array(temperatures)
print(f"The temperatures (fahrenheit) recorded in a city are: {temperatures_array}")
print(f"The minimum temperature is {temperatures_array.min()}")
print(f"The maximum temperature is {temperatures_array.max()}")
print(f"The average temperature is {temperatures_array.mean()}")
choice = input("do you want to see the graph of temperatures (y or n): ")
if choice.lower() == "yes" or choice.lower() == "y":
    plt.plot(temperatures_array,color="darkviolet",marker="o")
    plt.title("Temperatures (in degrees fahrenheit) in the past week")
    plt.xlabel("Day of week")
    plt.ylabel("Temperature (in degrees fahrenheit)")
    plt.show()
