import numpy as np

def scaling(sizes, M=1):
    rows = []
    for N in sizes:
        theta = np.arcsin(np.sqrt(M / N))
        r = max(1, int(np.floor(np.pi / (4 * theta))))
        rows.append({"N": N,
                     "classical_avg": (N + 1) / 2 if M == 1 else N / (M + 1),
                     "classical_worst": N - M + 1,
                     "grover": r,
                     "grover_p": float(np.sin((2*r + 1) * theta) ** 2)})
    return rows