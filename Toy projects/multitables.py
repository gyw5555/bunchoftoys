import itertools
import numpy as np
from bidict import bidict

import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix



# Set up Symmetry Group N
N = 4

ident = [i for i in range(N)]

Sym_N = list(itertools.permutations(ident))

pairs = {i:Sym_N[i] for i in range(len(Sym_N))}
index_to_elmt = bidict(pairs)
elmt_to_index = index_to_elmt.inverse

def group_operation(g: list[int], h: list[int]) -> list[int]:
    gh = []
    for i in h:
        gh.append(g[i])
    return tuple(gh)


# Build multiplication table (input into cf matrix)

multip_table = []

for g in Sym_N:
    row = []
    for h in Sym_N:
        gh = group_operation(g, h)
        row.append(elmt_to_index[gh])
    multip_table.append(row)

# print(multip_table)
arr_multip_table = np.array(multip_table)
print(arr_multip_table)
    
        
# Make it pretty with Seaborn heatmap

swag_multip_table = sns.heatmap(data=arr_multip_table)

plt.show()

