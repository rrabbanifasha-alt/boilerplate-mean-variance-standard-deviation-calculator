import numpy as np


def calculate(numbers):
    """
    Menghitung mean, variance, standard deviation, max, min, dan sum
    dari list berisi 9 angka yang diubah menjadi matriks 3x3.

    Urutan output setiap metrik: [axis=0 (kolom), axis=1 (baris), flattened]
    """
    if len(numbers) != 9:
        raise ValueError("List must contain nine numbers.")

    matrix = np.array(numbers).reshape(3, 3)

    calculations = {
        "mean": [
            matrix.mean(axis=0).tolist(),
            matrix.mean(axis=1).tolist(),
            matrix.mean().item(),
        ],
        "variance": [
            matrix.var(axis=0).tolist(),
            matrix.var(axis=1).tolist(),
            matrix.var().item(),
        ],
        "standard deviation": [
            matrix.std(axis=0).tolist(),
            matrix.std(axis=1).tolist(),
            matrix.std().item(),
        ],
        "max": [
            matrix.max(axis=0).tolist(),
            matrix.max(axis=1).tolist(),
            matrix.max().item(),
        ],
        "min": [
            matrix.min(axis=0).tolist(),
            matrix.min(axis=1).tolist(),
            matrix.min().item(),
        ],
        "sum": [
            matrix.sum(axis=0).tolist(),
            matrix.sum(axis=1).tolist(),
            matrix.sum().item(),
        ],
    }

    return calculations
