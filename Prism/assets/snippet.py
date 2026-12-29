from math import exp

def sigmoid(z, temperature=1.0):
    if temperature <= 0:
        raise ValueError("Expected T > 0")
    # Stable for either sign of z
    a = exp(-abs(z / temperature))
    p = 1 / (1 + a)
    return p if z >= 0 else a * p
