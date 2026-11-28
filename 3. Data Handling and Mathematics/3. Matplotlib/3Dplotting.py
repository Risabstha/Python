import matplotlib.pyplot as plt

fig = plt.figure()

ax = fig.add_subplot(111, projection="3d")      #* Create a 3D subplot in the figure, 111 means 1 row, 1 column, and this is the first subplot

x = [1, 2, 3, 4, 5]
y = [2, 4, 1, 5, 3]
z = [5, 3, 4, 2, 6]

ax.scatter(x, y, z)

plt.show()