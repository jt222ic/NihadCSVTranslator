import matplotlib.pyplot as plt
import numpy as np

data = np.array([
    [3.5, 2.4, 0.02, 0.5, 0.9],
    [4.1, 2.2, 0.01, -0.3, 0.85],
    [8.2, 0.5, 0.01, 1.2, 0.6],
    [10.0, -0.3, 0.00, 0.0, 0.5],
    [6.0, 1.5, 0.01, 0.7, 0.7],
    [3.7, 2.3, 0.03, -0.4, 0.88]
])

print("Radar data:\n", data)

fig = plt.figure()
ax = fig.add_subplot(projection='3d')

# coordinates
xs = data[:, 0]
ys = data[:, 1]
zs = data[:, 2]

ax.scatter(xs, ys, zs)

ax.set_xlabel('Range')
ax.set_ylabel('Azimuth')
ax.set_zlabel('Elevation')

plt.show()

