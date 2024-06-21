import os
from pymatgen.io.vasp.inputs import Poscar
from pymatgen.core.composition import Composition
from mendeleev import element

def get_same_group_elements(symbol):
    try:
        elem = element(symbol)
        group_num = elem.group.group_id
        main_group_elements = []
        for i in range(126):
            if i < 58 or i > 70:
                if i < 86:
                    try:
                        el = element(i+1)
                        if el.group.group_id == group_num:
                            main_group_elements.append(el.symbol)
                    except:
                        pass
        return main_group_elements
    
    except ValueError:
        print(f"Error: Element with symbol '{symbol}' not found in Mendeleev database.")
        return []

def replace_element_in_poscar(original_poscar_file, new_poscar_file, target_element, replacement_element):
    poscar = Poscar.from_file(original_poscar_file)
    structure = poscar.structure
    structure.replace_species({target_element: replacement_element})
    new_poscar = Poscar(structure, comment=poscar.comment)
    new_poscar.write_file(new_poscar_file)

output_dir = 'POSCARS'
os.makedirs(output_dir, exist_ok=True)

contcar_files = [filename for filename in os.listdir() if filename.startswith('POSCAR')]

for filename in contcar_files:
    poscar = Poscar.from_file(filename)
    composition = poscar.structure.composition
    print(composition)
    new_elements = []
    for ele in composition:
        same_group_elements = get_same_group_elements(str(ele))
        for j in range(len(same_group_elements)):
            target_element = str(ele)
            replacement_element = same_group_elements[j]
            if target_element != same_group_elements[j]:
                replace_element_in_poscar(filename, output_dir+'/POSCAR_'+filename+target_element+replacement_element, target_element, replacement_element)
