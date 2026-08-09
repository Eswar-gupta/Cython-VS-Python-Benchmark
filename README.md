# High-Frequency Trading (HFT) Math Function Optimization

## Problem Statement
Implementing complex mathematical functions (like European option pricing using Monte Carlo simulations) in pure Python takes a significant amount of time. Python is an interpreted language, meaning it has overhead from dynamic typing, object boxing, and interpreting bytecode during runtime. When running millions of iterations in a tight mathematical loop, this overhead drastically reduces performance, making pure Python unsuitable for High-Frequency Trading (HFT) where low latency is critical.

## Solutions

To overcome Python's performance bottleneck, we use **Cython**:

- **Cython**: Cython is a programming language that makes writing C extensions for Python as easy as Python itself. By adding static typing to variables and compiling the inner mathematical loops to C, Cython eliminates Python's interpreter overhead. The result is native machine code that executes at C-level speeds, making it highly predictable and ideal for low-latency HFT applications.

### Why not NumPy or Numba?
While **NumPy** and **Numba** are exceptional tools for general data science, they are intentionally excluded from this specific HFT pricing experiment:
- **NumPy** achieves speed via array vectorization, which requires allocating and managing massive blocks of memory under the hood. In HFT, we often need to evaluate pricing kernels tick-by-tick on a scalar level, avoiding large dynamic memory allocations entirely.
- **Numba** relies on Just-In-Time (JIT) compilation. JIT compilers introduce unpredictable "warm-up" times and can unexpectedly pause execution to recompile code at runtime. In low-latency trading systems, this unpredictability is unacceptable. We need the rock-solid, Ahead-Of-Time (AOT) predictable machine code that Cython provides.

## Testing and Results

We benchmarked a Monte Carlo European option pricer computing 2,000,000 inner-loop iterations (40,000 paths × 50 steps) comparing pure Python and Cython. Both implementations process the identical pre-generated normal shocks to ensure fair comparison.

| Implementation | Description | Average Time | Speed-up vs Pure Python |
| --- | --- | ---: | ---: |
| **Pure Python** | Explicit loops (Baseline) | ~1547 ms | 1.0× |
| **Cython** | Typed, compiled to C | ~104 ms | ~14.8× |

As observed in our local benchmarks, Cython delivers massive speedups (~14.8x) compared to pure Python on this machine architecture.

### Performance Visualizations

**Monte Carlo Simulation Speed-up:**
![MC speed-up](mc_speedup.png)


## Getting Started

We provide a robust `run.sh` script that automates the entire process. It will automatically:
1. Create and activate a Python virtual environment (`venv`).
2. Install all required dependencies.
3. Clear out any old cache files or previous builds to guarantee a fresh run.
4. Compile the Cython extension.
5. Run the benchmarks (averaging over 10 iterations) and generate the output graphs.

To run the entire suite, simply execute:
```bash
chmod +x run.sh
./run.sh
```

Once finished, the script will output `mc_speedup.png` directly to your directory.
