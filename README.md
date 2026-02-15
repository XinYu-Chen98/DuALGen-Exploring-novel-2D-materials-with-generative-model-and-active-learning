![image](https://github.com/user-attachments/assets/e273d5c6-bdf4-4546-ac6a-4c7939821f11)
**DuALGen** is a universal generative AI framework designed to overcome "data bias" in materials science. By coupling **Generative Active Learning** with **Predictive Active Learning**, DuALGen transcends existing knowledge boundaries to enable the autonomous and efficient exploration of unknown chemical spaces. The resulting 2D structures have been compiled into Gen2DB.

---

## 🌟 Key Highlights

- **Dual-Loop Synergy**: Synchronously improves structural diversity and mitigates predictive drift, biases rooted in data sparsity and concentrated structural distributions.
- **Exploration Efficiency**: Demonstrates a significant increase in the discovery rate of stable structures compared to standard generative methods.
- **Massive Discovery**: Identified 10,340 novel, thermodynamically stable 2D materials (archived in Gen2DB until 2025), expanding the diversity of the existing 2D material landscape.

---

## ⚙️ Environment Setup

The core dependencies of DuALGen (including PyTorch, Pymatgen, and various AL-related libraries) can be easily installed via the provided `.yaml` file. This ensures a consistent environment for reproducing our results.

```bash
# Create the environment from the yaml file
conda env create -f environment.yml

# Activate the environment
conda activate dualgen
```

---

## 🚀 How to Use

### 1. Structure Conversion
Use utils_Gen2Mat.py to convert model output tensors into standard crystal files.
```bash
#Usage
python utils_Gen2Mat.py <input_tensor_file> <output_directory>

#Example (cdvae output)
python utils_Gen2Mat.py eval_genAL.pt GenCIFs/
```

### 2. Formation Energy Prediction
Use eval_HeatOfFormation.py to evaluate the thermodynamic stability of generated structures.
```bash
# Usage
python eval_HeatOfFormation.py <cif_dir> <feature_file> <output_csv> <model_path>

# Example
python eval_HeatOfFormation.py GenCIFs/ Features.npy predicted_HoF.csv trained_HoF_model.pkl
```

### 3. Uniqueness Evaluation
Use eval_uniqueness.py to evaluate structural uniqueness and identify prototypes among the discovered materials.
```bash
# Usage
python eval_uniqueness.py --N <iteration_n> --folder_path <cif_dir> --outputproto <proto_file> --outputmaterials <rel_mat_file> --csvHoF <hof_csv> --csvoutput <final_csv>

# Example
python -u eval_uniqueness.py --N 1 --folder_path 'GenCIFs/' --outputproto 'proto/Gen_prototypesGen.pkl' --outputmaterials 'proto/Gen_relatedmaterialsGen.pkl' --csvHoF 'data_predicted_HoF.csv' --csvoutput 'Gen_evaluated_Uniq.csv'
```

### 4. Relative Energy Evaluation
Use eval_erel.py to calculate the relative energy ($E_{rel}$) of unique materials to further assess their experimental feasibility.
```bash
# Usage
python eval_erel.py <input_unique_csv> <output_erel_csv>

# Example
python eval_erel.py 'Gen_evaluated_Uniq.csv' 'Gen_predictH_Erel.csv'
```

### 5. Active Learning Sampling
Use utils_ALsampling.py to sample candidates with the highest novelty, stability, and diversity for the next iteration of the active learning loop.
```bash
# Usage
python utils_ALsampling.py --source_fold <cif_dir> --target_fold <sampled_dir> --gendata <erel_csv> --gen_features <feature_file>

# Example (Sampling for next AL loop)
python utils_ALsampling.py --source_fold 'GenCIFs/' --target_fold 'Gensampled/' --gendata 'Gen_predictH_Ehull.csv' --gen_features 'Features.npy'
```

### 6. High-Throughput Computing (HTC) Validation
Validate the stability and properties of sampled candidates using Density Functional Theory (DFT) via VASP.
You can utilize the pre-configured scripts in ./High-Throughput-Computing-Tools4vasp/ or build your own workflow to process the sampled CIFs.

### 7. Post-DFT Novelty Check
Use utils_CheckNovelty.py to identify unique materials among DFT-optimized structures and check for novelty against previous iterations.
```bash
# Usage
python utils_CheckNovelty.py --path_selected <current_ite_dir> --path_target <screened_dir> --task <task_name> --ite <iteration_number>

# Example (After DFT optimization)
python utils_CheckNovelty.py --path_selected 'select/' --path_target 'screen/' --task AL --ite 1
```

### 8. Data Feedback (Format Conversion)
Transform screened materials back into model input format (e.g., for CDVAE)
```bash
# Usage: python utils_CIF2CSV.py --path_screened_materials <dir> --file_data <csv> --file_dataref <csv> --csv_file <csv> --task <name> --ITE <num>
python utils_CIF2CSV.py --path_screened_materials 'screen/' --file_data 'energy.csv' --file_dataref 'ref_energy.csv' --csv_file 'output.csv' --task 'AL' --ITE '1'
```

### 9. Fail-Safe Filtering (Final Deduplication)
Finalize the dataset by removing duplicates and performing a sanity check on electronegativity and energy values before the next training cycle.
```bash
# Usage
python utils_FailSafe.py --old_data <previous_total_csv> --new_data <current_iteration_csv> --updated <final_merged_csv>

# Example
python utils_FailSafe.py --old_data 'output_old.csv' --new_data 'output.csv' --updated 'output_updated.csv'
```

---

## 📝 Citation
If you use this framework or the Gen2DB dataset, please cite our work:
```bash
@article{10.1093/nsr/nwag101,
    author = {Chen, Xinyu and Song, Zhilong and Lu, Shuaihua and Chen, Qian and Mo, Yuanqiu and Zhou, Qionghua and Wang, Jinlan},
    title = {Continuous discovery of novel 2D materials via dual active learning-driven generative models},
    journal = {National Science Review},
    pages = {nwag101},
    year = {2026},
    month = {02},
    issn = {2095-5138},
    doi = {10.1093/nsr/nwag101},
    url = {[https://doi.org/10.1093/nsr/nwag101](https://doi.org/10.1093/nsr/nwag101)}
}
```
