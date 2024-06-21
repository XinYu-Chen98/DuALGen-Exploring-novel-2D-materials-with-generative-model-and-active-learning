from pymatgen.core import Structure
from pymatgen.analysis.structure_matcher import StructureMatcher
import os

# 获取当前文件夹下所有以POSCAR开头的文件
file_list = [f for f in os.listdir(".") if f.startswith("POSCAR")]

structures = []

# 读取POSCAR文件并将其转换为Structure对象
for file_name in file_list:
    with open(file_name, "r") as f:
        poscar_content = f.read()
        structure = Structure.from_str(poscar_content, fmt="poscar")
        structures.append(structure)

# 使用StructureMatcher比较结构并删除重复的结构
sm = StructureMatcher()

unique_structures = []
duplicates = set()

for i, structure in enumerate(structures):
    is_duplicate = False
    for j, unique_structure in enumerate(unique_structures):
        if sm.fit(structure, unique_structure):
            is_duplicate = True
            duplicates.add(i)
            break
    if not is_duplicate:
        unique_structures.append(structure)

# 删除重复的结构文件
for index in sorted(duplicates, reverse=True):
    file_name = file_list[index]
    os.remove(file_name)
    print(f"Removed duplicate structure: {file_name}")

