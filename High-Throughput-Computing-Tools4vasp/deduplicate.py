# Import dependence
from pymatgen.core import Structure
from pymatgen.core.periodic_table import Element
from pymatgen.analysis.structure_matcher import StructureMatcher
from pymatgen.symmetry.analyzer import SpacegroupAnalyzer
import numpy as np
import os
import shutil
import pickle
import pandas as pd

# Also avalibale in VASPkit
def scale_vacuum_thickness(structure, target_vacuum_thickness):
    lattice = structure.lattice
    a, b, c = lattice.abc
    material_thickness, current_vacuum_thickness = get_thickness_vac(structure)
    new_c_length = material_thickness + target_vacuum_thickness
    scale_factor = new_c_length / c
    scaled_lattice = lattice.matrix.copy()
    scaled_lattice[2] *= scale_factor
    frac_coords = structure.frac_coords.copy()
    frac_coords[:, 2] /= scale_factor
    scaled_structure = Structure(scaled_lattice, structure.species, frac_coords)
    return scaled_structure

def get_thickness_vac(structure2D):
    lattice = structure2D.lattice
    c_length = lattice.c 
    z_coords = [site.frac_coords[2] for site in structure2D.sites]
    z_actual_coords = [z * c_length for z in z_coords]
    z_min = min(z_actual_coords)
    z_max = max(z_actual_coords)
    # Handling structures with atoms located at the periodic boundary (vacuum layer in the z-direction)
    if (z_max - z_min) > (c_length / 2):
        z_actual_coords = []
        for z in z_coords:
            if z < 0.5:
                z_actual_coords.append(z * c_length + c_length)
            else:
                z_actual_coords.append(z * c_length)
        z_min = min(z_actual_coords)
        z_max = max(z_actual_coords)
    material_thickness = z_max - z_min
    vacuum_thickness = c_length - material_thickness   
    return material_thickness,vacuum_thickness

def unify_crystals(struct):
    structS = scale_vacuum_thickness(struct, 15)
    structS.scale_lattice(40)
    lattice = structS.lattice
    coordinates = structS.frac_coords
    species = [Element("F") for _ in range(len(coordinates))]
    new_struct = Structure(lattice, species, coordinates)
    return(new_struct)

path_exist_generated = ['POSCAR/','screenAL1ER/','screenAL2/','screenAL2ER/','screenAL3/','screenAL3ER/','screenAL4/'] # Update according to your Active Learning (AL) iterations.
path_pref = '/mnt/c/Users/azere/Desktop/InverseDesign/' # Update according to your file path.
path_selected = '/mnt/c/Users/azere/Desktop/InverseDesign/selectAL4ER/' # Update according to your Active Learning iterations.
path_targrt = '/mnt/c/Users/azere/Desktop/InverseDesign/screenAL4ER/' # Update according to your Active Learning iterations.
exist = []
for pe in path_exist_generated:
    for file in os.listdir(path_pref+pe):
        structure = Structure.from_file(path_pref+pe+'/'+file)
        exist.append(structure)
# How much materials existed.
print(len(exist))

# Chech if there are exsited materials in this AL iteration
files_screened = []
for file in os.listdir(path_selected):
    structure = Structure.from_file(path_selected+'/'+file)
    s = 0
    for j in range(len(exist)):
        matcher = StructureMatcher()
        if matcher.fit(scale_vacuum_thickness(exist[j],15), scale_vacuum_thickness(structure,15)):
            s = 1
    if s == 1:
        print(file,'is not new!')
    if s == 0:
        files_screened.append(file)

# Copy new materials into new path
def copy_files_from_A_to_B(file_list, folder_A, folder_B):
    for filename in file_list:
        source_file = os.path.join(folder_A, filename)
        destination_file = os.path.join(folder_B, filename) 
        
        try:
            shutil.copy2(source_file, destination_file)
            print(f"Successfully copied {filename} from {folder_A} to {folder_B}")
        except FileNotFoundError:
            print(f"File {filename} not found in {folder_A}")
        except Exception as e:
            print(f"Error copying {filename}: {str(e)}")

#if not os.path.exists(folder_B):
os.makedirs(path_targrt)
copy_files_from_A_to_B(files_screened, path_selected, path_targrt)
