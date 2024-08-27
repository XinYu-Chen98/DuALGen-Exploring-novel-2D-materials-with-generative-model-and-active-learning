import pandas as pd
import os
import shutil
from pymatgen.io.vasp.inputs import Poscar
from pymatgen.core import Structure
from pymatgen.io.cif import CifWriter
from pymatgen.symmetry.analyzer import SpacegroupAnalyzer
from pymatgen.analysis.structure_matcher import StructureMatcher
import os
from collections import Counter
import csv

def str2list(strele):
    ele = strele.strip('[').strip(']').split(',')
    for i in range(len(ele)):
        ele[i] = ele[i].strip(' ')[1:-1]
    return(ele)

def is_subset(A, B):
    setA = set(A)
    setB = set(B)
    return setA <= setB

def remove_rows(df, rows_to_remove):
    modified_df = df.copy()
    modified_df = modified_df.drop(rows_to_remove)
    return modified_df

#Load seleced materials and energy files with convex hull reference energy file
path_screened_materials = 'screenAL2ER/'
file_data = 'HT4VASP/energy_per_atom_cal2ER.csv'
file_dataref = 'HT4VASP/energy_per_atom_ref2ER.csv'
df_data = pd.read_csv(file_data)
df_dataref = pd.read_csv(file_dataref)
files = os.listdir(path_screened_materials)
file_name = df_data['Folder'].values.tolist()
file_nameref = df_dataref['Folder'].values.tolist()
energy_data = df_data['Energy per Atom (eV)'].values.tolist()
energy_dataref = df_dataref['Energy per Atom (eV)'].values.tolist()

#Matching CDVAE mp-20 example
ids = []
cifs = []
material_ids = []
e_above_hulls = []
elements = []
spacegroup_numbers = []
pretty_formulas = []
band_gaps = []
formation_energy_per_atoms = []

#Owing to different naming of directly generated materials and element replaced materials, different methods are used
#for direct generation
for i in range(len(files)):
    print('R2_'+str(i))
    print(files[i])
    if files[i] in file_name:
        print(energy_data[file_name.index(files[i])]-energy_dataref[file_nameref.index(files[i])])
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
        ids.append('R2_'+str(i))
        material_ids.append(files[i])
        e_above_hulls.append(energy_data[file_name.index(files[i])]-energy_dataref[file_nameref.index(files[i])])
        formation_energy_per_atoms.append(energy_data[file_name.index(files[i])])
        elements.append(ele)
        spacegroup_numbers.append(space_group)
        cifs.append(CifWriter(structure))
        pretty_formulas.append(elecount)
        band_gaps.append(1)

#for ER
for i in range(len(files)):
    print('R2ER_'+str(i))
    print(files[i])
    if 'POSCAR_'+files[i]+'_CONTCAR' in file_name:
        print(energy_data[file_name.index('POSCAR_'+files[i]+'_CONTCAR')]-energy_dataref[file_nameref.index('POSCAR_'+files[i]+'_CONTCAR')])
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
        ids.append('R2ER_'+str(i))
        material_ids.append(files[i])
        e_above_hulls.append(energy_data[file_name.index('POSCAR_'+files[i]+'_CONTCAR')]-energy_dataref[file_nameref.index('POSCAR_'+files[i]+'_CONTCAR')])
        formation_energy_per_atoms.append(energy_data[file_name.index('POSCAR_'+files[i]+'_CONTCAR')])
        elements.append(ele)
        spacegroup_numbers.append(space_group)
        cifs.append(CifWriter(structure))
        pretty_formulas.append(elecount)
        band_gaps.append(1)

#Export .csv file
csv_file = "outputR2ER.csv"
headers = ['Unnamed: 0','cif','material_id','e_above_hull','elements','spacegroup.number','pretty_formula','band_gap','formation_energy_per_atom']
with open(csv_file, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(headers)
    for row in zip(ids,cifs,material_ids,e_above_hulls,elements,spacegroup_numbers,pretty_formulas,band_gaps,formation_energy_per_atoms):
        writer.writerow(row)
print(f"CSV file '{csv_file}' created.")

#Load previously generated materials and currently materials, removing materials with higher E_form/Atom
old_data = 'output_updated.csv'
new_data = 'outputR2ER.csv'
df_old_data = pd.read_csv(old_data)
df_new_data = pd.read_csv(new_data)
id_old = df_old_data['material_id'].values.tolist()
id_ite = df_old_data['Unnamed: 0'].values.tolist()
ele_type_old = df_old_data['elements'].values.tolist()
cifs_old = df_old_data['cif'].values.tolist()
energy_old = df_old_data['formation_energy_per_atom'].values.tolist()
id_new = df_new_data['material_id'].values.tolist()
ele_type_new = df_new_data['elements'].values.tolist()
cifs_new = df_new_data['cif'].values.tolist()
energy_new = df_new_data['formation_energy_per_atom'].values.tolist()
for i in range(len(ele_type_new)):
    ele_type_new[i] = str2list(ele_type_new[i])
for i in range(len(ele_type_old)):
    ele_type_old[i] = str2list(ele_type_old[i])
removeid_old = []
removeid_new = []
for i in range(len(ele_type_new)):
    for j in range(len(ele_type_old)):
        if is_subset(ele_type_new[i], ele_type_old[j]):
            if energy_new[i]-energy_old[j] < -0.2:
                ele_new, num_new = get_ele_num(cifs_new[i])
                print(ele_new, num_new)
                print('ChargeNeuturalCheck_New: ',CN(ele_new, num_new))
                ele_old, num_old = get_ele_num(cifs_old[j])
                print(ele_old, num_old)
                print('ChargeNeuturalCheck_Old: ',CN(ele_old, num_old))
                if CN(ele_new, num_new):
                    CN1 = 1
                else:
                    CN1 = 0
                if CN(ele_old, num_old):
                    CN2 = 1
                else:
                    CN2 = 0
                if CN1 == 1 or CN1+CN2 == 0:
                    print(i,j)
                    print(ele_type_new[i], ele_type_old[j])
                    print(id_new[i], id_old[j]+id_ite[j])
                    print(energy_new[i],energy_old[j],energy_new[i]-energy_old[j])
                    print('Eliminating previously generated material:',j)
                    if j not in removeid_old:
                        removeid_old.append(j)
                if CN1 == 0 and CN2 == 1 and energy_new[i]-energy_old[j] < -0.5:
                    print(i,j)
                    print(ele_type_new[i], ele_type_old[j])
                    print(id_new[i], id_old[j]+id_ite[j])
                    print(energy_new[i],energy_old[j],energy_new[i]-energy_old[j])
                    print('***Check CN Eliminating previously generated material:',j)
                    if j not in removeid_old:
                        removeid_old.append(j)
            print('')
        if is_subset(ele_type_old[j], ele_type_new[i]):
            if energy_new[i]-energy_old[j] > 0.2:
                ele_new, num_new = get_ele_num(cifs_new[i])
                print(ele_new, num_new)
                print('ChargeNeuturalCheck_New: ',CN(ele_new, num_new))
                ele_old, num_old = get_ele_num(cifs_old[j])
                print(ele_old, num_old)
                print('ChargeNeuturalCheck_Old: ',CN(ele_old, num_old))
                if CN(ele_new, num_new):
                    CN1 = 1
                else:
                    CN1 = 0
                if CN(ele_old, num_old):
                    CN2 = 1
                else:
                    CN2 = 0
                if CN2 == 1 or CN1+CN2 == 0:
                    print(i,j)
                    print(ele_type_new[i], ele_type_old[j])
                    print(id_new[i], id_old[j]+id_ite[j])
                    print(energy_new[i],energy_old[j],energy_new[i]-energy_old[j])
                    print('Eliminating new generated material:',i)
                    if i not in removeid_new:
                        removeid_new.append(i)
                if CN2 == 0 and CN1 == 1 and energy_new[i]-energy_old[j] > 0.5:
                    print(i,j)
                    print(ele_type_new[i], ele_type_old[j])
                    print(id_new[i], id_old[j]+id_ite[j])
                    print(energy_new[i],energy_old[j],energy_new[i]-energy_old[j])
                    print('***Check CN Eliminating new generated material:',i)

                    if i not in removeid_new:
                        removeid_new.append(i)
            print('')
        #print(sorted(ele_type_old[0]))
modified_df_old_data = remove_rows(df_old_data , removeid_old)
modified_df_new_data = remove_rows(df_new_data , removeid_new)
combined_data = pd.concat([modified_df_old_data,modified_df_new_data]).reset_index(drop=True)
#Deduplicate
removeid_combined = []
cifs = combined_data['cif'].values.tolist()
ids = combined_data['material_id'].values.tolist()
e = combined_data['formation_energy_per_atom'].values.tolist()
structures = []
for i in range(len(cifs)):
    structure = Structure.from_str(cifs[i],fmt='cif')
    structures.append(structure)
for i in range(len(structures)):
    for j in range(i + 1,len(structures)):
        matcher = StructureMatcher(ltol = 0.3, stol = 0.2, angle_tol = 10)
        if matcher.fit(structures[i], structures[j]):
            print(i,j)
            print(ids[i],ids[j])
            print(e[i],e[j])
            if e[i] > e[j]:
                removeid_combined.append(i)
            else:
                removeid_combined.append(j)
combined_data_new = remove_rows(combined_data,removeid_combined)
combined_data_new.to_csv('output_updated2ER.csv',index=False)
