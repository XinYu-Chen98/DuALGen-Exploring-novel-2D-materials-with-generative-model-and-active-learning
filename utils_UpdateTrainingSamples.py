import pandas as pd
import os
import shutil
from pymatgen.io.vasp.inputs import Poscar
from pymatgen.core import Structure
from pymatgen.io.cif import CifWriter
from pymatgen.symmetry.analyzer import SpacegroupAnalyzer
import os
from collections import Counter

path_screened_materials = 'screen/'
file_data = 'HT4VASP/energy_per_atom_cal.csv'
file_dataref = 'HT4VASP/energy_per_atom_ref.csv'
df_data = pd.read_csv(file_data)
df_dataref = pd.read_csv(file_dataref)

ids = []
cifs = []
material_ids = []
e_above_hulls = []
elements = []
spacegroup_numbers = []
pretty_formulas = []
band_gaps = []
formation_energy_per_atoms = []

files = os.listdir(path_screened_materials)
file_name = df_data['Folder'].values.tolist()
file_nameref = df_dataref['Folder'].values.tolist()
energy_data = df_data['Energy per Atom (eV)'].values.tolist()
energy_dataref = df_dataref['Energy per Atom (eV)'].values.tolist()

for i in range(len(files)):
    print('R'+str(i))
    print(files[i])
    print(files[i].split('_')[1]+'_'+files[i].split('_')[2])
    print(energy_data[file_name.index(files[i][:-8])]-energy_dataref[file_nameref.index(files[i][:-8])])
    structure = Poscar.from_file(path_screened_materials+files[i]).structure
    eles = [site.specie.symbol for site in structure]
    ele = list(set(eles))
    elec = Counter(ele)
    elecount = ''
    for element, count in elec.items():
        elecount+=element
        elecount+=str(count)
        elecount+=' '
    print(elecount)
    sga = SpacegroupAnalyzer(structure)
    space_group = sga.get_space_group_number()
    print(ele)
    print(space_group)
    print()
    ids.append('R'+str(i))
    material_ids.append(files[i].split('_')[1]+'_'+files[i].split('_')[2])
    e_above_hulls.append(energy_data[file_name.index(files[i][:-8])]-energy_dataref[file_nameref.index(files[i][:-8])])
    formation_energy_per_atoms.append(energy_data[file_name.index(files[i][:-8])])
    elements.append(ele)
    spacegroup_numbers.append(space_group)
    cifs.append(CifWriter(structure))
    pretty_formulas.append(elecount)
    band_gaps.append(1)

csv_file = "outputR1.csv"
headers = ['Unnamed: 0','cif','material_id','e_above_hull','elements','spacegroup.number','pretty_formula','band_gap','formation_energy_per_atom']

with open(csv_file, mode='w', newline='') as file:
    writer = csv.writer(file) 
    writer.writerow(headers) 
    for row in zip(ids,cifs,material_ids,e_above_hulls,elements,spacegroup_numbers,pretty_formulas,band_gaps,formation_energy_per_atoms):
        writer.writerow(row)

print(f"CSV file '{csv_file}' created")