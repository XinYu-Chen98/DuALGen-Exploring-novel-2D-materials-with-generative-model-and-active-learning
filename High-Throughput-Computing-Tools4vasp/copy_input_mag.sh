#!/bin/bash

# 获取test文件夹中的文件列表
files=("OPTCELL" "vasp.sh")

# 定义需要考虑自旋极化的元素列表
spin_elements=("Sc" "Ti" "V" "Cr" "Mn" "Fe" "Co" "Ni" "Cu" "Zn"
               "Y" "Zr" "Nb" "Mo" "Tc" "Ru" "Rh" "Pd" "Ag" "Cd"
               "Hf" "Ta" "W" "Re" "Os" "Ir" "Pt" "Au" "Hg"
               "La" "Ce" "Pr" "Nd" "Pm" "Sm" "Eu" "Gd" "Tb" "Dy"
               "Ho" "Er" "Tm" "Yb" "Lu" "Ac" "Th" "Pa" "U" "Np"
               "Pu" "Am" "Cm" "Bk" "Cf" "Es" "Fm" "Md" "No" "Lr")

# 遍历每个以POSCAR开头的文件夹
for folder in POSCAR*/; do
    # 检查POSCAR文件是否存在
    if [ -f "$folder/POSCAR" ]; then
        # 读取POSCAR文件并检查是否含有自旋极化元素
        contains_spin_element=false
        for element in "${spin_elements[@]}"; do
            if grep -q "$element" "$folder/POSCAR"; then
                contains_spin_element=true
                break
            fi
        done

        # 根据是否含有自旋极化元素选择对应的INCAR文件
        if $contains_spin_element; then
            cp "test/INCAR_SPIN" "$folder/INCAR"
            echo "Copied INCAR_SPIN to $folder"
        else
            cp "test/INCAR" "$folder/INCAR"
            echo "Copied INCAR to $folder"
        fi

        # 复制其他文件到每个以POSCAR开头的文件夹中
        for file in "${files[@]}"; do
            if [ -f "test/$file" ]; then
                cp "test/$file" "$folder"
            else
                echo "File test/$file does not exist."
            fi
        done

    else
        echo "POSCAR file does not exist in $folder"
    fi
done

