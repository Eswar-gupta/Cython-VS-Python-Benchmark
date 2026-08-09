from __future__ import annotations

import sys
import time
import statistics
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import python_algos

try:
    import cython_algos
    CYTHON_AVAILABLE = True
except ImportError as exc:
    CYTHON_AVAILABLE = False
    CYTHON_IMPORT_ERROR = exc

def bench(fn, N, repeats=10, warmups=1):
    for _ in range(warmups):
        fn(N)
    
    samples = []
    for _ in range(repeats):
        t0 = time.perf_counter()
        fn(N)
        samples.append(time.perf_counter() - t0)
    
    return statistics.mean(samples)

def main():
    if not CYTHON_AVAILABLE:
        print("Cython extension not available. Run setup.py build_ext --inplace")
        return

    scales = [100, 1000, 10000, 100000]
    repeats = 10
    
    tasks = {
        "Math (Monte Carlo)": (python_algos.task_math_python, cython_algos.task_math_cython),
        "Array (Prime Sieve)": (python_algos.task_sieve_python, cython_algos.task_sieve_cython),
        "String (Caesar Cipher)": (python_algos.task_string_python, cython_algos.task_string_cython)
    }
    
    results = {task: {"python": [], "cython": []} for task in tasks}
    
    print(f"Running Diverse Skills Benchmark (Repeats: {repeats})")
    print("-" * 60)
    
    for scale in scales:
        print(f"Scale N = {scale:,}")
        for task_name, (fn_py, fn_cy) in tasks.items():
            py_time = bench(fn_py, scale, repeats)
            cy_time = bench(fn_cy, scale, repeats)
            
            results[task_name]["python"].append(py_time * 1e6) # microseconds
            results[task_name]["cython"].append(cy_time * 1e6)
            
            speedup = py_time / cy_time if cy_time > 0 else 0
            print(f"  {task_name:<25}: Python {py_time*1e3:>8.3f} ms | Cython {cy_time*1e3:>8.3f} ms | Speedup {speedup:>5.1f}x")
        print()

    # Plot 1: Latency vs Input Size (Log-Log)
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    fig.suptitle("Algorithm latency vs input size (log-log): Python vs Cython", fontsize=14)
    
    for i, (task_name, data) in enumerate(results.items()):
        ax = axes[i]
        ax.plot(scales, data["python"], marker='o', label="Python", markersize=4)
        ax.plot(scales, data["cython"], marker='o', label="Cython", markersize=4)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_title(task_name)
        ax.set_xlabel("Input size N")
        ax.set_ylabel("Latency (µs)")
        ax.grid(True, which="both", ls=":", alpha=0.5)
        ax.legend(fontsize=9)
        
        # Add text box for speedup
        speedup = data["python"][-1] / data["cython"][-1] if data["cython"][-1] > 0 else 0
        text_str = f"Cython is {speedup:.1f}x faster\n(at N=100,000)"
        props = dict(boxstyle='round', facecolor='wheat', alpha=0.5)
        ax.text(0.05, 0.95, text_str, transform=ax.transAxes, fontsize=10,
                verticalalignment='top', bbox=props)
    
    fig.tight_layout()
    fig.savefig("Algorithium_wise_latesy_graphs.png", dpi=120)
    plt.close(fig)
    print("Saved latency chart to Algorithium_wise_latesy_graphs.png")
    
    # Plot 2: Final Benchmark Results at N = 10^5
    print("-" * 60)
    print("Final Benchmark Results (N = 100,000)")
    print("-" * 60)
    
    final_speedups = {}
    for task_name, data in results.items():
        # Get the final scale (10^5) index which is -1
        py_final = data["python"][-1]
        cy_final = data["cython"][-1]
        speedup = py_final / cy_final
        final_speedups[task_name] = speedup
        print(f"{task_name:<25}: {speedup:.1f}x faster in Cython")
        
    names = list(final_speedups.keys())
    values = [final_speedups[n] for n in names]
    
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(names, values, color=["#1f77b4", "#d62728", "#2ca02c"])
    ax.set_ylabel("Speed-up vs pure Python (×)")
    ax.set_title("Final Benchmark: Cython Speedup at N = 100,000\n(Average over 10 repetitions)")
    
    # Adding value labels on top of bars
    for bar, v in zip(bars, values):
        ax.annotate(f"{v:.1f}×", 
                    xy=(bar.get_x() + bar.get_width() / 2, v),
                    xytext=(0, 4), textcoords="offset points",
                    ha="center", va="bottom", fontweight="bold")
                    
    fig.tight_layout()
    fig.savefig("final_benchmark.png", dpi=120)
    plt.close(fig)
    print("Saved final benchmark chart to final_benchmark.png")

if __name__ == "__main__":
    main()
