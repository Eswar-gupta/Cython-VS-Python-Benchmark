import math

def task_math_python(N):
    """Task 1: Math/Floating Point (Monte Carlo Pricing Simulation)"""
    result = 0.0
    for i in range(N):
        s = 100.0
        for j in range(50):
            # Deterministic math heavy on floats to simulate pricing paths
            s *= math.exp((0.05 - 0.5 * 0.04) * 0.02 + 0.2 * math.sqrt(0.02) * ((i + j) % 3 - 1.0))
        if s > 100.0:
            result += s - 100.0
    return result

def task_sieve_python(N):
    """Task 2: Integer Array (Prime Sieve of Eratosthenes)"""
    if N < 2: 
        return 0
    sieve = [True] * (N + 1)
    sieve[0] = sieve[1] = False
    
    p = 2
    while p * p <= N:
        if sieve[p]:
            for i in range(p * p, N + 1, p):
                sieve[i] = False
        p += 1
    
    count = 0
    for p in range(2, N + 1):
        if sieve[p]: 
            count += 1
    return count

def task_string_python(N):
    """Task 3: String Manipulation (Caesar Cipher)"""
    text = "A" * N
    result = []
    for char in text:
        # Shift character by 3 and wrap around
        shifted = chr((ord(char) - 65 + 3) % 26 + 65)
        result.append(shifted)
    return "".join(result)
