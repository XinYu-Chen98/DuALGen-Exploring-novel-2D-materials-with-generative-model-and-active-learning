import os
import shutil

# 定义POSCARS文件夹路径
poscars_folder = "POSCARS"
current_directory = os.getcwd()
poscars_directory = os.path.join(current_directory, poscars_folder)

# 获取POSACRS文件夹下的所有文件名
if os.path.exists(poscars_directory) and os.path.isdir(poscars_directory):
    files = os.listdir(poscars_directory)
    
    # 创建文件夹并复制文件
    for file in files:
        file_path = os.path.join(poscars_directory, file)
        if os.path.isfile(file_path):
            new_folder_name = file
            new_folder_path = os.path.join(current_directory, new_folder_name)
            
            try:
                os.mkdir(new_folder_path)
                print(f"Created folder: {new_folder_name}")
            except FileExistsError:
                print(f"Folder '{new_folder_name}' already exists")
            
            # 复制文件到新文件夹
            destination = os.path.join(new_folder_path, "POSCAR")
            shutil.copy2(file_path, destination)
            print(f"Copied '{file}' to '{new_folder_path}'")
else:
    print("POSCARS folder does not exist or is not a directory.")
