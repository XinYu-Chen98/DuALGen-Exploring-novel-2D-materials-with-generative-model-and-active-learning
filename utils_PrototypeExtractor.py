from pymatgen.core import Structure
from pymatgen.core.periodic_table import Element
from pymatgen.analysis.structure_matcher import StructureMatcher
from pymatgen.symmetry.analyzer import SpacegroupAnalyzer
import numpy as np
import os
import pickle

###Funtions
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

def unify_crystals(struct):
    structS = scale_vacuum_thickness(struct, 15)
    structS.scale_lattice(40)
    lattice = structS.lattice
    coordinates = structS.frac_coords
    species = [Element("F") for _ in range(len(coordinates))]
    new_struct = Structure(lattice, species, coordinates)
    return(new_struct)

#Extract 2D structural prototypes!
prototypes = []
prototypessym = []
relatedmaterials = []
folder_path = '/POSCAR'
files = os.listdir(folder_path)
for file in files:
    print(file)
    state = 0
    structure = Structure.from_file(folder_path+'/'+file)
    unified_structure = unify_crystals(structure)
    matcher = StructureMatcher(ltol = 0.3, stol = 0.2, angle_tol = 10)
    for i in range(len(prototypes)):
        if matcher.fit(prototypes[i], unified_structure):
            relatedmaterials[i].append(file)
            state = 1
            break
    if state == 0:
        prototypes.append(unified_structure)
        unified_structure.to(filename="proto/prototype_from_"+file+".cif")
        analyzer = SpacegroupAnalyzer(unified_structure)
        spacegroup = analyzer.get_space_group_symbol()
        prototypessym.append(spacegroup)
        relatedmaterials.append([file])

print('Number of unscreened prototypes',len(prototypes))

#Screen prototypes with more than 10 different materials to minimize the chance of coincidence.
#Screen prototypes with less than 10 atoms in a unit cell to reduce complexity.
screened_prototypes = []
screened_prototypessym = []
screened_relatedmaterials = []
for i in range(len(prototypes)):
    atom_num = len(prototypes[i].frac_coords)
    if atom_num < 11 and len(relatedmaterials[i]) > 10:
        screened_prototypes.append(prototypes[i])
        screened_prototypessym.append(prototypessym[i])
        screened_relatedmaterials.append(relatedmaterials[i])

#Save prototypes
os.mkdir('proto')
with open('proto/prototypessym2024.pkl', 'wb') as file:
    pickle.dump(prototypessym, file)
with open('proto/relatedmaterials2024.pkl', 'wb') as file:
    pickle.dump(relatedmaterials, file)
with open('proto/prototypesC2DB2024.pkl', 'wb') as file:
    pickle.dump(prototypes, file)
with open('proto/screened_prototypessym2024.pkl', 'wb') as file:
    pickle.dump(screened_prototypessym, file)
with open('proto/screened_relatedmaterials2024.pkl', 'wb') as file:
    pickle.dump(screened_relatedmaterials, file)
with open('proto/screened_prototypesC2DB2024.pkl', 'wb') as file:
    pickle.dump(screened_prototypes, file)

