# cython: language_level=3
# cython: boundscheck=False
# cython: wraparound=False
# cython: cdivision=True
import numpy as np
cimport numpy as cnp
from libc.math cimport exp, sqrt

def price_european_option(double S0, double K, double r, double sigma, double T, Z, str option="call"):
    cdef cnp.ndarray[cnp.float64_t, ndim=2] Z_arr = np.ascontiguousarray(Z, dtype=np.float64)
    cdef double[:, ::1] z = Z_arr
    cdef Py_ssize_t n_paths = z.shape[0]
    cdef Py_ssize_t n_steps = z.shape[1]
    cdef Py_ssize_t i, j
    cdef double dt = T / n_steps
    cdef double drift = (r - 0.5 * sigma * sigma) * dt
    cdef double vol = sigma * sqrt(dt)
    cdef bint is_call = (option == "call")
    cdef double payoff_sum = 0.0
    cdef double s, payoff, z_sum

    for i in range(n_paths):
        s = S0
        for j in range(n_steps):
            s *= exp(drift + vol * z[i, j])
        if is_call:
            payoff = s - K
        else:
            payoff = K - s
        if payoff > 0.0:
            payoff_sum += payoff

    cdef double discount = exp(-r * T)
    return discount * payoff_sum / n_paths
