import random
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

i = 1
date = []
date_valore = {}

while i <= 28 :
    date.append(f'{i} Febbraio 1989')
    
    i += 1
    if i == 29:
     break
    

print()

for el in date:
    date_valore[el] = random.randint(1,100)



df = pd.DataFrame.from_dict(date_valore, orient = 'index', columns = ['Valore'])


plt.figure(figsize=(12, 6))
plt.plot(df.index, df['Valore'], marker='o')
plt.xticks(rotation=45)  # per rendere leggibili le date
plt.xlabel("Data")
plt.ylabel("Valore")
plt.title("Valori casuali nel tempo")
plt.tight_layout()
plt.show()