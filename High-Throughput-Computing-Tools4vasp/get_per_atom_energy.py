import os
import pandas as pd
from pymatgen.io.vasp import Outcar, Poscar

# Initialize a list to hold the results
results = []

# Loop over all directories starting with "POSCAR"
for dir_name in os.listdir('.'):
    if os.path.isdir(dir_name) and dir_name.startswith('POSCAR'):
        try:
            # Load the POSCAR file to get the number of atoms
            poscar_path = os.path.join(dir_name, 'POSCAR')
            poscar = Poscar.from_file(poscar_path)
            num_atoms = sum(poscar.natoms)
            
            # Load the OUTCAR file to get the total energy
            outcar_path = os.path.join(dir_name, 'OUTCAR')
            outcar = Outcar(outcar_path)
            total_energy = outcar.final_energy
            
            # Calculate the average energy per atom
            avg_energy_per_atom = total_energy / num_atoms

            print(dir_name,total_energy,num_atoms,avg_energy_per_atom)
            # Append the results to the list
            results.append({
                'Folder': dir_name,
                'Number of Atoms': num_atoms,
                'Total Energy (eV)': total_energy,
                'Energy per Atom (eV)': avg_energy_per_atom
            })
        
        except Exception as e:
            print(f"Error processing {dir_name}: {e}")

# Create a DataFrame from the results
df = pd.DataFrame(results)

# Save the DataFrame to a CSV file
df.to_csv('energy_per_atom.csv', index=False)

print("Results saved to energy_per_atom.csv")

