import numpy as np
import matplotlib.pyplot as plt
import cv2

#======================1-b=============================
def translation_matrix(a, b):
    return np.array([
        [1, 0, a],
        [0, 1, b],
        [0, 0, 1]
    ])


#======================1-c=============================
def rotation_matrix(theta):
    theta = np.radians(theta)

    return np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta),  np.cos(theta), 0],
        [0,0,1]
    ])

#======================1-d=============================
def scale_matrix(sx, sy=None):

    if sy is None:
        sy = sx

    return np.array([
        [sx,0,0],
        [0,sy,0],
        [0,0,1]
    ])


#======================1-e=============================
def rotate_around_point():

    T1 = translation_matrix(-100, -200)
    R = rotation_matrix(30)
    T2 = translation_matrix(100, 200)

    return T2 @ R @ T1

#======================2=============================
rectangle = np.array([
    [-1, -0.5, 1],
    [ 1, -0.5, 1],
    [ 1,  0.5, 1],
    [-1,  0.5, 1],
    [-1, -0.5, 1]
])

#טרנפורמציות
R30 = rotation_matrix(30)
R45 = rotation_matrix(45)
Sx2 = scale_matrix(2,1)


rect_rot = rectangle @ R30.T
rect_rot_scale = rectangle @ (R45 @ Sx2).T
rect_scale_rot = rectangle @ (Sx2 @ R45).T

plt.figure()

plt.plot(rectangle[:,0], rectangle[:,1], label="original")

plt.plot(rect_rot[:,0], rect_rot[:,1], label="rotate 30")

plt.plot(rect_rot_scale[:,0], rect_rot_scale[:,1],
         label="rotate 45 then scale")

plt.plot(rect_scale_rot[:,0], rect_scale_rot[:,1],
         label="scale then rotate")

plt.legend()

plt.gca().set_aspect('equal', adjustable='box')

plt.title("Rectangle Transformations")

plt.show()

#======================3=============================
def bilinear_interpolation(alpha, beta, I00, I01, I10, I11):

    value = (1-alpha)*(1-beta)*I00 \
          + alpha*(1-beta)*I10 \
          + (1-alpha)*beta*I01 \
          + alpha*beta*I11

    return value

def nearest_neighbor(alpha, beta, I00, I01, I10, I11):

    if alpha < 0.5 and beta < 0.5:
        return I00

    elif alpha >= 0.5 and beta < 0.5:
        return I10

    elif alpha < 0.5 and beta >= 0.5:
        return I01

    else:
        return I11

#בדיקה
alpha = 0.3
beta = 0.7

I00 = 10
I01 = 20
I10 = 30
I11 = 40

print("Bilinear:", bilinear_interpolation(alpha,beta,I00,I01,I10,I11))
print("Nearest:", nearest_neighbor(alpha,beta,I00,I01,I10,I11))