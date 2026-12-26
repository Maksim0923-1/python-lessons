import numpy as np

table = np.genfromtxt('ABBREV.csv', delimiter=';', dtype=None,
                      names=True, encoding='utf8')
names = table['Shrt_Desc']
calories = table['Energ_Kcal']
sugar = table['Sugar_Tot_g']
protein = table['Protein_g']
vitamin = table['Vit_C_mg']

print(np.sort(names[calories == calories.max()])[-1])
print(np.sort(names[sugar == sugar.min()])[0])
print(np.sort(names[protein == protein.max()])[0])
print(names[vitamin.argmax()])
