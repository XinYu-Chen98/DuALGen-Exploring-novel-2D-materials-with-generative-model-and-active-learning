#!/bin/bash

# 获取当前目录下所有以POSCAR开头的文件夹
folders=$(find . -maxdepth 1 -type d -name "POSCAR*")

# 循环处理每个文件夹
for folder in $folders; do
    # 进入文件夹
    cd "$folder"
    vaspkit << EOF
1
102
1
0.04
EOF

    vaspkit << EOF
1
103
EOF

    # 返回上一级目录
    cd ..
done
