## Quantum BogoSort (Qiskit Implementation)

A Python implementation of the "Quantum Bogosort" algorithm using Qiskit and Grover's Algorithm.

> **Warning:** This is an educational proof-of-concept. Due to the exponential growth of permutations (N!), this simulation is only viable for lists of length 3 or 4. Trying to sort a list of length 5+ may crash your computer or take an extremely long time to simulate.

---

### Prerequisites
- Python 3.x
- Qiskit SDK
- Qiskit Aer simulator
- numpy

Install dependencies:
```bash
pip install qiskit qiskit-aer numpy
```

---

### How to Run
1. Save the Python code into a file named `quantum_bogosort.py`.
2. Edit the `__main__` section at the bottom of the file to change the input list (keep it small!):
    ```python
    if __name__ == "__main__":
        # Recommended: List length of 3
        my_list = [3, 1, 2]
        sorter = QuantumBogoSort(my_list)
        sorter.run()
    ```
3. Run the script:
    ```bash
    python quantum_bogosort.py
    ```

---

### How it Works
Instead of destroying parallel universes (as the meme suggests), this implementation uses Grover's Search Algorithm to find the correct permutation index.

1. **Map Permutations:** Generate all possible shuffles of the list (e.g., for `[3,1,2]`, the permutations are `[1,2,3]`, `[3,2,1]`, etc.).
2. **Superposition (The Multiverse):** Initialize qubits to represent every permutation index simultaneously using Hadamard gates.
3. **The Oracle (The Judge):** A quantum circuit identifies the state corresponding to the sorted list and flips its phase (marks it).
4. **The Diffuser (The Amplifier):** Invert the probabilities about the mean. This amplifies the probability of the "marked" sorted state and suppresses the "unsorted" states.
5. **Measurement:** Collapse the wavefunction. Due to the amplification, we observe the sorted list with near 100% probability.

---

### Time Complexity
| Algorithm          | Type       | Complexity   | Note                              |
|--------------------|------------|--------------|-----------------------------------|
|QuickSort           |Classical   |O(N log N)    |Standard efficientsorting.         |
|Classical Bogosort  |Brute Force |O(N * N!)     |Practically infinite time.         |
|Quantum Bogosort    |Quantum     |O(sqrt(N!))   |Quadratic speedup over bruteforce. |

> While faster than the classical brute force, $\sqrt{N!}$ is still asymptotically slower than standard sorting algorithms ($N \log N$). This project demonstrates Grover's Search, not a practical sorting method.

---

### Hardware & Simulation Limits
To simulate a quantum computer on your classic laptop, you need to store the state vector in RAM. This grows exponentially.

- **List Size 3:** Requires ~3 qubits. (Instant)
- **List Size 4:** Requires ~5 qubits. (Fast)
- **List Size 5:** Requires ~7 qubits. (Slower)
- **List Size 10:** Requires ~22 qubits. (Requires massive RAM, likely impossible on a laptop).

---

### License
This project is open source and available for educational purposes. Feel free to modify and experiment!
