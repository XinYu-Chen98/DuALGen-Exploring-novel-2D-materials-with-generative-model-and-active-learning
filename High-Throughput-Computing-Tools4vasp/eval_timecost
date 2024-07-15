#!/bin/bash

# 输出文件名
output_csv="calculation_times.csv"

# 写入CSV文件的标题行
echo "Folder,CPU Time (sec)" > $output_csv

# 查找所有以POSCAR开头的文件夹
for folder in POSCAR*/; do
    # 检查OUTCAR文件是否存在
    if [[ -f "$folder/OUTCAR" ]]; then
        # 提取Total CPU time used (sec)的值
        cpu_time=$(grep "Total CPU time used (sec):" "$folder/OUTCAR" | awk '{print $6}')
        
        # 默认值，如果没有找到CPU time则设为0
        if [[ -z "$cpu_time" ]]; then
            cpu_time=0
        fi
        
        # 将结果写入CSV文件
        echo "${folder%,},$cpu_time" >> $output_csv
    else
        # 如果OUTCAR文件不存在，记录为0
        echo "${folder%,},0" >> $output_csv
    fi
done

echo "Calculation times have been saved to $output_csv"
