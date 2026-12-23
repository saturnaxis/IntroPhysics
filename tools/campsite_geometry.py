"""Authoring-only calibration for the shared campsite illustration."""
from pathlib import Path
import numpy as np

BACKGROUND = Path(__file__).resolve().parents[1] / 'Chapter02/figures/campsite-background.png'
# Pixel-edge coordinates, origin at upper left. Artwork anchors are illustrative.
PIXEL_A = np.array([200., 920.])
PIXEL_B = np.array([960., 350.])
# Similarity transform: preserve square pixels and physical distances; rotate
# artwork coordinates to align the camp-to-pond direction with the 45-degree model.
U = np.array([1., 1.]) / np.sqrt(2)
A = np.zeros(2)
B = 6 * U
C = 4.5 * U
D = 3.3 * U
GRID_KM = 1.

def pixel_to_km(pixel):
    delta = (PIXEL_B - PIXEL_A) * [1, -1]
    angle = np.pi / 4 - np.arctan2(delta[1], delta[0])
    rotation = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
    return ((np.asarray(pixel) - PIXEL_A) * [1, -1]) @ rotation.T * (6 / np.linalg.norm(delta))

if __name__ == '__main__':
    assert np.allclose(pixel_to_km(PIXEL_A), A)
    assert np.allclose(pixel_to_km(PIXEL_B), B)
    assert np.allclose([np.linalg.norm(B-A), np.linalg.norm(C-A), np.linalg.norm(D-C), np.linalg.norm(B-D)], [6, 4.5, 1.2, 2.7])
    assert np.allclose((C-A)+(D-C)+(B-D), B-A)
    basis = pixel_to_km(PIXEL_A + np.eye(2))
    assert np.isclose(np.linalg.norm(basis[0]), np.linalg.norm(basis[1]))
    assert np.isclose(basis[0] @ basis[1], 0)
    print('Campsite calibration: endpoints, distances, closure and isotropic scale passed')
