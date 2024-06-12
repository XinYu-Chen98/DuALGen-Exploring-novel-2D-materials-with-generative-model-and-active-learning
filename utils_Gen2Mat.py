#!/usr/bin/env python
# coding: utf-8

# In[3]:


import torch
from pymatgen.core import Structure
import numpy as np
import os

def generate_cif(lattice, atomnum, atomcord, name):
    # Create Structure object
    structure = Structure(lattice, atomnum, atomcord, to_unit_cell=True)
    
    # Generate .cif files
    cif_string = structure.to(fmt="cif")
    with open("GenCIFs/"+name+".cif", "w") as f:
        f.write(cif_string)

def generate_lattice_matrix(lattice_constants, lattice_angles):
    # Extract lattice and angles
    a, b, c = lattice_constants
    alpha, beta, gamma = lattice_angles
    
    # Ang2Rad
    alpha_rad = np.radians(alpha)
    beta_rad = np.radians(beta)
    gamma_rad = np.radians(gamma)
    
    # Get lattice matrix
    a1 = a
    a2 = b * np.cos(gamma_rad)
    a3 = c * np.cos(beta_rad)
    b2 = b * np.sin(gamma_rad)
    b3 = (c * (np.cos(alpha_rad) - np.cos(beta_rad) * np.cos(gamma_rad))) / np.sin(gamma_rad)
    c3 = np.sqrt(c**2 - a3**2 - b3**2)
    lattice_matrix = np.array([[a1, 0, 0],
                               [a2, b2, 0],
                               [a3, b3, c3]])
    
    return lattice_matrix

# Load eval_gen.pt file
checkpoint = torch.load('eval_gen.pt', map_location=torch.device('cpu'))
#print(checkpoint)

# Extract info
frac_coords = checkpoint['frac_coords']  # (num_evals, N, 3)
atom_types = checkpoint['atom_types']    # (num_evals, N)
lengths = checkpoint['lengths']          # (num_evals, M, 3)
angles = checkpoint['angles']            # (num_evals, M, 3)
num_atoms = checkpoint['num_atoms']      # (num_evals, M)

os.mkdir('GenCIFs')
for i in range(len((num_atoms.tolist()[0]))):
    atomnum = num_atoms.tolist()[0][i]
    lattice = lengths.tolist()[0][i]
    langles = angles.tolist()[0][i]
    start = sum(num_atoms.tolist()[0][:i])
    atomtype = atom_types.tolist()[0][start:start+atomnum]
    atomcord = frac_coords.tolist()[0][start:start+atomnum]
    latticem = generate_lattice_matrix(lattice, langles)
    generate_cif(latticem, atomtype, atomcord,str(i))
    #print(atomnum,atomtype)


# In[ ]:




