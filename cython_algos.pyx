# cython: language_level=3
# cython: boundscheck=False
# cython: wraparound=False
# cython: cdivision=True

from libc.math cimport exp, sqrt
from libc.stdlib cimport malloc, free

def task_math_cython(int N):
    cdef int i, j
    cdef double result = 0.0
    cdef double s
    cdef double drift = (0.05 - 0.5 * 0.04) * 0.02
    cdef double vol = 0.2 * sqrt(0.02)
    
    for i in range(N):
        s = 100.0
        for j in range(50):
            s *= exp(drift + vol * ((i + j) % 3 - 1.0))
        if s > 100.0:
            result += s - 100.0
    return result

def task_sieve_cython(int N):
    if N < 2: 
        return 0
    
    cdef char* sieve = <char*>malloc(N + 1)
    cdef int i, p, count
    
    for i in range(N + 1):
        sieve[i] = 1
    sieve[0] = 0
    sieve[1] = 0
    
    p = 2
    while p * p <= N:
        if sieve[p]:
            for i in range(p * p, N + 1, p):
                sieve[i] = 0
        p += 1
        
    count = 0
    for p in range(2, N + 1):
        if sieve[p]:
            count += 1
            
    free(sieve)
    return count

def task_string_cython(int N):
    cdef char* text = <char*>malloc(N + 1)
    cdef int i
    
    for i in range(N):
        text[i] = b'A'
    text[N] = 0 
    
    for i in range(N):
        text[i] = (text[i] - 65 + 3) % 26 + 65
        
    cdef str result = text[:N].decode('ascii')
    free(text)
    return result
