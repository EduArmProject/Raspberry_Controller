import numpy as np

# 1. Cotes géométriques réelles de ton prototype (en mètres)
d1 = 0.12  # Hauteur base -> épaule
a2 = 0.25  # Longueur du bras


def mgd(theta1, theta2):
    """Modèle Géométrique Direct : angles (rad) -> position (x, y, z)"""
    px = a2 * np.cos(theta1) * np.cos(theta2)
    py = a2 * np.sin(theta1) * np.cos(theta2)
    pz = d1 + a2 * np.sin(theta2)
    return np.array([px, py, pz])


def mgi(px, py, pz):
    """Modèle Géométrique Inverse : position (x, y, z) -> angles (rad)"""
    theta1 = np.arctan2(py, px)
    r = np.sqrt(px**2 + py**2)
    theta2 = np.arctan2(pz - d1, r)
    return theta1, theta2

def mci(theta1, theta2, vx, vy, vz):
    if np.isclose(np.cos(theta2), 0, atol=1e-3):
        raise ValueError(
            "Singularité atteinte (bras vertical : theta2 = +-pi/2)"
        )
    s1, c1 = np.sin(theta1), np.cos(theta1)
    s2, c2 = np.sin(theta2), np.cos(theta2)

    J_plus = np.array([
        [-s1 / (a2 * c2), c1 / (a2 * c2), 0.0],
        [-c1 * s2 / a2, -s1 * s2 / a2, c2 / a2],
    ])
    return J_plus @ np.array([vx, vy, vz])
