#!/bin/bash

# 获取当前目录下所有以POSCAR开头的文件夹
folders=$(find . -maxdepth 1 -type d -name "POSCAR*")

# 循环处理每个文件夹
for folder in $folders; do
    # 检查 vasp.sh 是否存在于文件夹中
    if [ -f "$folder/vasp.sh" ]; then
        # 进入文件夹
        cd "$folder"
        
        # 提交计算任务
        sbatch < vasp.sh
        
        # 返回上一级目录
        cd ..
    else
        echo "File vasp.sh does not exist in $folder"
    fi
done

