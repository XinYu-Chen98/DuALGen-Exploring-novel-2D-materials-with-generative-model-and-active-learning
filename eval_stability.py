#Import matminer featurizers and pymatgen
from pymatgen.core import Lattice, Structure, Molecule
from matminer.datasets import load_dataset
from matminer.featurizers.base import MultipleFeaturizer
from matminer.featurizers.composition import ElementProperty, Stoichiometry, ValenceOrbital, IonProperty
from matminer.featurizers.structure import (SiteStatsFingerprint, StructuralHeterogeneity,
                                            ChemicalOrdering, StructureComposition, MaximumPackingEfficiency)
from matminer.featurizers.conversions import DictToObject
#Import basics
from os import listdir   
import os 
import pandas as pd
import csv
import numpy as np
import random
import matplotlib.pyplot as plt
from scipy import stats
import pickle
import eventlet
import random
from tqdm import tqdm

#Featurize generated materials with MAGPIE npj Comput. Mater. 2, 16028 (2016)
def build_feature_from_cif(path_cif):
    featurizer = MultipleFeaturizer([
    #SiteStatsFingerprint.from_preset("CoordinationNumber_ward-prb-2017"),
    #StructuralHeterogeneity(),
    ChemicalOrdering(),
    MaximumPackingEfficiency(),
    #SiteStatsFingerprint.from_preset("LocalPropertyDifference_ward-prb-2017"),
    StructureComposition(Stoichiometry()),
    StructureComposition(ElementProperty.from_preset("magpie")),
    StructureComposition(ValenceOrbital(props=['frac'])),
    StructureComposition(IonProperty(fast=True))
    ])
    #help(featurizer)
    NAME = []
    STR = []
    ciflist = listdir(path_cif)
    for i in tqdm(range(len(ciflist))):#read POSCAR from file path
        try:
            cif = ciflist[i]
            structuremg = Structure.from_file(path_cif+cif)
            STR.append(structuremg)
            NAME.append(cif)
        except:
            print('Error! When featurize'+cif)
    X = featurizer.featurize_many(STR,ignore_errors=True)
    return(NAME,X)

#Featurize generated materials
path_cif_gen = 'GenCIFs/'
name_gen,feature_gen = build_feature_from_cif(path_cif_gen)

#Load HoF model
with open('trained_HoF_model.pkl', 'rb') as file:
    gbr = pickle.load(file)
pred_gen = gbr.predict(feature_gen)
#Save .csv file
df = pd.DataFrame()
df['name'] = name_gen
df['Hform'] = pred_gen
df.to_csv('Gen_predicted_HoF.csv', index=False)