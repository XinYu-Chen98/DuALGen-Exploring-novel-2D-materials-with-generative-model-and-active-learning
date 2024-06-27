import pandas as pd
import os
import shutil

file_data = 'energy_per_atom.csv'
file_dataref = 'Ehull_Cont/energy_per_atom.csv'
df_data = pd.read_csv(file_data)
df_dataref = pd.read_csv(file_dataref)

file_data = df_data['Folder'].values.tolist()
file_dataref = df_dataref['Folder'].values.tolist()
energy_data = df_data['Energy per Atom (eV)'].values.tolist()
energy_dataref = df_dataref['Energy per Atom (eV)'].values.tolist()

selected = []
for i in range(len(file_data)):
    if file_data[i] in file_dataref:
        idx = file_dataref.index(file_data[i])
        deltaE = energy_data[i] - energy_dataref[idx]
        if deltaE < 0.2:
            selected.append(file_data[i])

print(len(selected))

folders_to_process = selected
target_folder = 'select'

for folder in folders_to_process:
    folder_path = os.path.join(os.getcwd(), folder)
    if os.path.exists(folder_path) and os.path.isdir(folder_path):
        target_path = os.path.join(os.getcwd(), target_folder)
        os.makedirs(target_path, exist_ok=True)
        for file_name in os.listdir(folder_path):
            if file_name == 'CONTCAR':
                source_file = os.path.join(folder_path, file_name)
                destination_file = os.path.join(target_path, f'{folder}_CONTCAR')
                shutil.copy(source_file, destination_file)
                print(f'复制 {file_name} 到 {target_folder}/{folder}_CONTCAR')

print('操作完成。')