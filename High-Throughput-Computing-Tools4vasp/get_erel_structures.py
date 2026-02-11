import json
import shutil
from pymatgen.io.vasp.inputs import Poscar
from pymatgen.core import Structure
from pymatgen.core.lattice import Lattice
from pymatgen.io.xyz import XYZ
from pymatgen.io.cif import CifWriter
import os
import numpy as np
from pymatgen.symmetry.analyzer import SpacegroupAnalyzer
import pandas as pd
import pickle

def find_minimum_hform(target):
    hof = []
    pcs = []
    for i in range(len(elements)):
        unique_items = list(set(elements[i]))
        if set(unique_items).issubset(set(target)):
            hof.append(hform[i])
            pcs.append(poscar[i])
    pc = pcs[hof.index(min(hof))]
    return min(hof),pc

def read_poscar_elements(poscar_path):
    elements = []
    try:
        with open(poscar_path, 'r') as file:
            lines = file.readlines()
            if len(lines) > 5:
                elements_line = lines[5].strip()
                elements = elements_line.split()
    except Exception as e:
        print(f"Error reading {poscar_path}: {e}")
    return elements

def create_folders_and_read_elements():
    current_dir = os.getcwd()
    target_dir = os.path.join(current_dir, "Ehull_Cont")
    if not os.path.exists(target_dir):
        os.mkdir(target_dir)
        print(f"Created directory: {target_dir}")
    for item in os.listdir(current_dir):
        item_path = os.path.join(current_dir, item)
        if os.path.isdir(item_path) and item.startswith("POSCAR"):
            new_folder_path = os.path.join(target_dir, item)
            if not os.path.exists(new_folder_path):
                os.mkdir(new_folder_path)
                print(f"Created subdirectory: {new_folder_path}")
            poscar_file_path = os.path.join(item_path, 'POSCAR')
            if os.path.isfile(poscar_file_path):
                elements = read_poscar_elements(poscar_file_path)
                print(f"Elements in {poscar_file_path}: {elements}")
                try:
                    pcs = find_minimum_hform(elements)[1]
                    pcs.write_file(new_folder_path+"/POSCAR")
                except:
                    print('no known convex hull structures for ', current_dir)
                

if __name__ == "__main__":
    with open('dataHoFC2DB.pkl', 'rb') as f:
        loaded_data = pickle.load(f)

    elements = loaded_data['elements']
    hform = loaded_data['hform']
    poscar = loaded_data['poscar']
    create_folders_and_read_elements()
