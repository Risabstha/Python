import matplotlib.pyplot as plt
import numpy as np

#? Mathematical function visualization : You can visualize mathematical functions using NumPy and Matplotlib.

x = np.linspace(-10, 10, 1000)  #* Generate 1000 points between -10 and 10 ( the more points you generate, the smoother the curve will be)

y = np.sin(x)  #* Calculate the sine of each point

plt.plot(x, y, label="Sine Function", color="blue")  #* Create a line plot for the sine function
plt.xlabel("X-axis: Sine wave")              #* Set the label for the X-axis
plt.ylabel("Y-axis: sin(x)")                 #* Set the label for the Y-axis
plt.title("Sine Function Visualization")
plt.legend()                        #* Show the legend
plt.grid(True)                      #* Show a grid
plt.show()