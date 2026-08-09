# Cython Performance Analyzer

## Problem Statement
Implementing computationally heavy tasks in pure Python often takes a significant amount of time. Because Python is an interpreted language, it suffers from overhead due to dynamic typing, object boxing, and interpreting bytecode at runtime. When running millions of iterations, this overhead drastically reduces performance. Our goal is to overcome Python's interpreter overhead to achieve predictable, high-speed, and low-latency execution using native extensions.

## Solutions

To overcome Python's performance bottleneck on the CPU, we use **Cython**:

- **Cython**: Cython is a programming language that is a superset of Python. It allows you to write code that looks like standard Python (in `.pyx` files), but gives you the ability to add C-style static types. 
  
  **How it works:** The Cython compiler translates your `.pyx` code into highly-optimized C code, which is then compiled into a native machine-code extension. When Python imports this extension, the inner loops run at raw machine-code speeds, completely bypassing the slow Python interpreter!

### Why not NumPy or Numba?
While **NumPy** and **Numba** are exceptional tools for data science, they are excluded from this specific CPU-bound experiment for a few reasons:
- **GPUs:** Libraries like NumPy and Numba (via CUDA) can leverage GPUs to process massive arrays in parallel, which completely outperforms standard CPU execution. Pure Python and basic C extensions do not have native GPU advantages. Since this analyzer is strictly focused on optimizing single-core CPU execution, comparing against GPU-accelerated libraries would not be an apples-to-apples comparison.
- **Dynamic Memory & JIT:** On the CPU, NumPy relies on allocating large blocks of memory for array vectorization, and Numba relies on Just-In-Time (JIT) compilation which introduces unpredictable warm-up pauses. Cython gives us pure, predictable, Ahead-Of-Time (AOT) compiled execution without large memory footprints.

## Performance Benchmark

We test Cython's capabilities across three fundamentally diverse programming tasks. Each algorithm represents a different type of computational workload:

1. **Math & Tight Loops (Monte Carlo Pricing)**: Simulating option prices to test raw floating-point arithmetic.
2. **Integer Array / Memory (Prime Sieve)**: Finding primes (Sieve of Eratosthenes) to test integer logic and memory array lookups.
3. **String Manipulation (Caesar Cipher)**: Shifting characters to test string manipulation, which is historically slow in Python but highly optimized in C.

### Testing Methodology
The automated benchmark script runs each of the three algorithms at scaling input sizes ($N = 100, 1,000, 10,000$, and $100,000$). At each scale, the script performs 10 full repetitions and takes the average time to ensure highly stable and accurate results. 

### Performance Visualizations

**Algorithm Latency vs Input Size (Log-Log):**
![Latency vs input size](Algorithium_wise_latesy_graphs.png)

**Final Cython Speedups at N = 100,000:**
![Final benchmark results](final_benchmark.png)

At scale ($N=100,000$), Cython achieves incredible speedups: **~47x faster** for pure math and **~64x faster** for string manipulation!

### Why these specific speedups?
* **String Manipulation (~64x):** Python strings are immutable. This means modifying a string character-by-character in pure Python forces the system to constantly allocate and destroy new string objects in memory. In Cython, we represent the text as a raw C character array (`char*`), allowing us to instantly mutate characters in-place with zero memory overhead.
* **Math & Tight Loops (~47x):** In pure Python, everything is an object. Multiplying two numbers requires the interpreter to constantly check their types and box/unbox the result. By explicitly defining C-types (`cdef double`), Cython translates the mathematical loop into pure CPU instructions.
* **Integer Arrays (~3x):** The Prime Sieve algorithm relies heavily on random-access memory lookups rather than heavy CPU math. Python's built-in lists are already highly optimized under the hood (implemented as arrays of pointers in C). Since the physical limit here is memory fetch speed (RAM caching) rather than processor speed, the gap between Python and C is noticeable but smaller.

## Getting Started

We provide a robust `run.sh` script that automates the entire process. It will automatically:
1. Create and activate a Python virtual environment (`venv`).
2. Install all required dependencies.
3. Clear out any old cache files or previous builds to guarantee a fresh run.
4. Compile the Cython extension.
5. Run the benchmarks and generate the output graphs.

To run the entire suite, simply execute:
```bash
chmod +x run.sh
./run.sh
```

Once finished, the script will output `Algorithium_wise_latesy_graphs.png` and `final_benchmark.png` directly to your directory.

---

## 💼 Resume Bullet Points

*If you are using this project for your resume, here are a few ways you can highlight your work depending on the role you are applying for:*

### For Software Development Engineering (SDE) Roles:
* Designed a performance analysis suite comparing pure Python and Cython across diverse computational paradigms (math, memory arrays, and string manipulation).
* Optimized character-level string manipulation bottlenecks by **64x** and raw mathematical loops by **47x** using Ahead-Of-Time (AOT) compiled Cython extensions.
* Automated the full build, test, and visualization pipeline using bash scripting and Matplotlib, ensuring reproducible benchmarking across environments.

### For Quantitative / Low-Latency Systems Roles:
* Developed a low-latency benchmarking framework evaluating the interpreter overhead of Python for tight algorithmic loops.
* Implemented European option pricing natively in Cython, bypassing dynamic memory allocation and JIT compilation to achieve deterministic execution and a **47x** latency reduction.
* Profiled algorithm complexity at scaling sizes ($N=10^5$), proving the necessity of static typing and C-level memory access for tick-by-tick computational models.
