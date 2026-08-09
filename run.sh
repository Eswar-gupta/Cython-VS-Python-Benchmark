#!/bin/bash
set -e

echo "=== Setting up environment ==="
# Check if we are in a virtual environment
if [[ "$VIRTUAL_ENV" != "" ]]; then
    echo "Virtual environment already activated at $VIRTUAL_ENV"
else
    if [ ! -d "venv" ]; then
        echo "Creating new virtual environment 'venv'..."
        python3 -m venv venv
    fi
    echo "Activating virtual environment..."
    source venv/bin/activate
fi

echo "=== Installing dependencies ==="
pip install -r requirements.txt

echo "=== Clearing caches and old builds ==="
rm -rf build/
rm -rf __pycache__/
rm -f cython_algos.c
rm -f *.so
rm -f *.pyd
find . -type d -name "__pycache__" -exec rm -r {} + 2>/dev/null || true

echo "=== Building Cython extension ==="
python setup.py build_ext --inplace

echo "=== Running benchmarks ==="
# Increased repeats (10) and using average instead of median for more stable results
python benchmark.py

echo "=== Done! Images saved: Algorithium_wise_latesy_graphs.png, final_benchmark.png ==="
