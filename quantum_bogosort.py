import numpy as np
import math
import itertools
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
from qiskit.circuit.library import MCMT, ZGate

class QuantumBogoSort:
    def __init__(self, data_list):
        self.original_data = data_list
        # Generate all possible permutations (The "Multiverse")
        self.permutations = list(itertools.permutations(data_list))
        self.n_perms = len(self.permutations)
        
        # Calculate needed qubits: 2^n_qubits >= n_permutations
        self.n_qubits = math.ceil(math.log2(self.n_perms))
        
        # Find which index holds the sorted list (The "Target")
        self.sorted_data = tuple(sorted(data_list))
        try:
            self.target_index = self.permutations.index(self.sorted_data)
        except ValueError:
            print("Error: Sorted state not found in permutations.")
            return

        print(f"Sorting: {self.original_data}")
        print(f"Total Permutations (Universe States): {self.n_perms}")
        print(f"Target Sorted State Index: {self.target_index} (Binary: {self.target_index:0{self.n_qubits}b})")

    def create_oracle(self):
        """
        Marks the state that corresponds to the sorted list.
        In a theoretical 'Bogosort', this destroys incorrect universes.
        In reality, it flips the phase of the correct state.
        """
        oracle_qc = QuantumCircuit(self.n_qubits)
        
        # Convert target index to binary string (e.g., 5 -> '101')
        target_bin = f"{self.target_index:0{self.n_qubits}b}"
        
        # 1. Flip X gates to align the target state to |11...1>
        # (If target is 101, we flip the middle qubit so 101 becomes 111)
        for i, bit in enumerate(reversed(target_bin)):
            if bit == '0':
                oracle_qc.x(i)
                
        # 2. Apply Multi-Controlled Z gate (Phase Flip on |11...1>)
        # This marks the specific state
        oracle_qc.h(self.n_qubits - 1)
        oracle_qc.mcx(list(range(self.n_qubits - 1)), self.n_qubits - 1)
        oracle_qc.h(self.n_qubits - 1)
        
        # 3. Undo X flips to return qubits to original basis
        for i, bit in enumerate(reversed(target_bin)):
            if bit == '0':
                oracle_qc.x(i)
                
        oracle_qc.name = " Oracle (Is Sorted?) "
        return oracle_qc

    def create_diffuser(self):
        """
        Grover Diffusion Operator.
        Inverts all amplitudes about the mean.
        This makes the 'marked' sorted state grow in probability.
        """
        qc = QuantumCircuit(self.n_qubits)
        
        # Apply H to all
        qc.h(range(self.n_qubits))
        # Apply X to all
        qc.x(range(self.n_qubits))
        
        # Multi-controlled Z
        qc.h(self.n_qubits - 1)
        qc.mcx(list(range(self.n_qubits - 1)), self.n_qubits - 1)
        qc.h(self.n_qubits - 1)
        
        # Undo X
        qc.x(range(self.n_qubits))
        # Undo H
        qc.h(range(self.n_qubits))
        
        qc.name = " Diffuser "
        return qc

    def run(self):
        # 1. Initialize Circuit
        qc = QuantumCircuit(self.n_qubits, self.n_qubits)
        
        # 2. Create Superposition (Create the multiverse)
        qc.h(range(self.n_qubits))
        
        # 3. Calculate optimal Grover iterations
        # roughly (pi/4) * sqrt(N)
        n_iterations = int(math.pi / 4 * math.sqrt(2**self.n_qubits))
        print(f"Running {n_iterations} Grover iterations...")

        # 4. Apply Oracle and Diffuser loop
        oracle = self.create_oracle()
        diffuser = self.create_diffuser()
        
        for _ in range(n_iterations):
            qc.append(oracle, range(self.n_qubits))
            qc.append(diffuser, range(self.n_qubits))
            
        # 5. Measure
        qc.measure(range(self.n_qubits), range(self.n_qubits))
        
        # 6. Execute Simulation
        simulator = AerSimulator()
        compiled_circuit = transpile(qc, simulator)
        result = simulator.run(compiled_circuit, shots=1024).result()
        counts = result.get_counts()
        
        # 7. Interpret Results
        # Find the state with the highest probability
        most_frequent_bitstring = max(counts, key=counts.get)
        measured_index = int(most_frequent_bitstring, 2)
        
        print("\n--- QUANTUM RESULT ---")
        print(f"Most frequent state measured: |{most_frequent_bitstring}> (Index {measured_index})")
        
        if measured_index < len(self.permutations):
            result_list = self.permutations[measured_index]
            print(f"Collapsed Universe contains list: {list(result_list)}")
            
            if result_list == self.sorted_data:
                print("SUCCESS: The list is sorted!")
            else:
                print("FAILURE: Quantum noise or not enough iterations.")
        else:
            print("FAILURE: Measured index is out of bounds (ghost state).")

# --- EXECUTION ---
if __name__ == "__main__":
    # Keep the list small (3 items = 6 permutations = 3 qubits)
    # 4 items = 24 permutations = 5 qubits (Simulation gets slower)
    my_list = [10, 4, 4, 7, 8, 2]
    
    sorter = QuantumBogoSort(my_list)
    sorter.run()