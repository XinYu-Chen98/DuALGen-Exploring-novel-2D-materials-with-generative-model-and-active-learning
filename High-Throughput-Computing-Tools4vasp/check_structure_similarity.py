import os
import shutil
from pymatgen.core import Structure
from pymatgen.analysis.structure_matcher import StructureMatcher

def read_structure(file_path):
    """
    Reads a structure from a given file path using pymatgen's Structure class.
    """
    try:
        structure = Structure.from_file(file_path)
        return structure
    except Exception as e:
        print(f"Error reading structure from {file_path}: {e}")
        return None

def check_structures_match(poscar, contcar):
    """
    Checks if two structures match using pymatgen's StructureMatcher.
    """
    structure_matcher = StructureMatcher()

    try:
        poscar_structure = read_structure(poscar)
        contcar_structure = read_structure(contcar)

        if poscar_structure and contcar_structure:
            return structure_matcher.fit(poscar_structure, contcar_structure)
        else:
            return False
    except Exception as e:
        print(f"Error during structure matching: {e}")
        return False

def main():
    # Get all directories in the current directory that start with 'POSCAR'
    directories = [d for d in os.listdir('.') if os.path.isdir(d) and d.startswith('POSCAR')]
    
    for directory in directories:
        poscar_path = os.path.join(directory, 'POSCAR')
        contcar_path = os.path.join(directory, 'CONTCAR')

        if os.path.exists(poscar_path) and os.path.exists(contcar_path):
            is_match = check_structures_match(poscar_path, contcar_path)
            if is_match:
                print(f"The structures in {directory} match.")
                contcars_dir = os.path.join('.', 'CONTCARS')
                os.makedirs(contcars_dir, exist_ok=True)
                new_contcar_path = os.path.join(contcars_dir, f"{directory}_CONTCAR")
                shutil.copyfile(contcar_path, new_contcar_path)
                print(f"Saved CONTCAR file to {new_contcar_path}.")
            else:
                print(f"The structures in {directory} do not match.")
        else:
            print(f"Skipping {directory}: POSCAR or CONTCAR file not found.")

if __name__ == "__main__":
    main()

