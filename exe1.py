import numpy as np
import matplotlib.pyplot as plt
import cv2

# ====================== 1 =====================
#א
# פונקציה שממירה מעלות לרדיאנים
def degrees_to_radians(deg):
    rad = deg * np.pi / 180
    return rad


# ב
degrees_list = [0, 1, 5, 10, 30, 45, 90, 180]

print("degrees,radians,sin,cos")

for d in degrees_list:
    r = degrees_to_radians(d)
    s = np.sin(r)
    c = np.cos(r)

    print(f"{d},{r},{s},{c}")


# ====================== 3 =====================
theta = np.radians(30)
r_30 = np.array([[np.cos(theta), -np.sin(theta)],
                  [np.sin(theta),  np.cos(theta)]])

sx_2 = np.array([[2, 0],
                 [0, 1]])

rs = r_30 @ sx_2
sr = sx_2 @ r_30

# קודקודי המלבן: (1, 0.5), (1, -0.5), (-1, -0.5), (-1, 0.5)
rectangle = np.array([[1, 0.5], [1, -0.5], [-1, -0.5], [-1, 0.5], [1, 0.5]]).T

def plot_shape(shape, title, color):
    plt.plot(shape[0, :], shape[1, :], color=color, label=title)

plt.figure(figsize=(8,8))

plot_shape(rectangle, 'Original', 'black')

rect_r30 = r_30 @ rectangle
plot_shape(rect_r30, 'Rotate 30', 'blue')

rect_sx2 = sx_2 @ rectangle
plot_shape(rect_sx2, 'Scale X=2', 'green')

rect_rs = rs @ rectangle
plot_shape(rect_rs, 'RS (Scale then Rot)', 'red')

rect_sr = sr @ rectangle
plot_shape(rect_sr, 'SR (Rot then Scale)', 'orange')

plt.axis('equal')
plt.legend()
plt.grid(True)
plt.title("Transformations Comparison")
plt.show()