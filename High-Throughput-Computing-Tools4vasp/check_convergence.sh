#!/bin/bash

# 统计总的子文件夹数量
total_folders=0
# 没有收敛的子文件夹数量
non_converged_folders=()

# 遍历当前目录下所有以POSCAR开头的子文件夹
for dir in POSCAR*/; do
    if [ -d "$dir" ]; then
        total_folders=$((total_folders + 1))
        # 检查子文件夹中的log文件
        log_file="${dir}/log"
        if [ -f "$log_file" ]; then
            # 获取log文件的最后一行
            last_line=$(tail -n 1 "$log_file")
	    #echo "$last_line"
            # 检查最后一行是否以"reached required accuracy"开头
            if [[ "$last_line" != *"reached required accuracy"* ]]; then
                non_converged_folders+=("$dir")
            fi
        else
            echo "Warning: Log file not found in $dir"
        fi
    fi
done

# 输出结果
echo "Total folders starting with 'POSCAR': $total_folders"
if [ ${#non_converged_folders[@]} -eq 0 ]; then
    echo "All tasks have converged."
else
    echo "Tasks in the following folders have not converged:"
    for folder in "${non_converged_folders[@]}"; do
        echo "$folder"
    done
fi
