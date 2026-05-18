import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

gasolina = pd.read_csv('gasolina.csv')

sns.lineplot(data=gasolina, x='dia', y='venda')

plt.title('Preço da gasolina/Dia')
plt.xlabel('Dia')
plt.ylabel('Preço')
plt.grid(True)

plt.savefig('gasolina.png')
