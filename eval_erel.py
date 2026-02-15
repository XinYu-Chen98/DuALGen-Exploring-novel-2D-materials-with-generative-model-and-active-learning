from pathlib import Path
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
    #ids = []
    pcs = []
    for i in range(len(elements)):
        unique_items = list(set(elements[i]))
        if set(unique_items).issubset(set(target)):
            hof.append(hform[i])
            #ids.append(file_path[i])
            pcs.append(poscar[i])
    #pt = ids[hof.index(min(hof))]
    pc = pcs[hof.index(min(hof))]
    return min(hof),pc

# Load HoF in C2DB Ver.2024
with open('dataHoFC2DB.pkl', 'rb') as f:
    loaded_data = pickle.load(f)

elements = loaded_data['elements']
hform = loaded_data['hform']
poscar = loaded_data['poscar']

pdtemp = pd.read_csv('Gen_evaluated_Uniq.csv')
Erel = []
elems = pdtemp['elements'].values.tolist()
hof = pdtemp['Hform'].values.tolist()
for i in range(len(elems)):
    list_ele = eval(elems[i])
    print(list(set(list_ele)))
    try:
        print(hof[i] - find_minimum_hform(list(set(list_ele)))[0])
        Erel.append(hof[i] - find_minimum_hform(list(set(list_ele)))[0])
    except:
        print('unknown')
        Erel.append(hof[i])
pdtemp['erel'] = Erel
pdtemp.to_csv('Gen_predictH_Erel.csv', index=False)
