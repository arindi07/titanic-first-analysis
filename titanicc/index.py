import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#это я загружаю свои данные и это именно мои не встроенные
df = pd.read_csv('train.csv')

print(df.head())#первые 5 строк инфы
print(df.info())#просмотр информации о данных
print(df.describe())#статистика по числовым колонам

print(df['Survived'].value_counts())#сколько выжило и нет
print(df['Survived'].mean()*100,'%')#процент выживших
print(df.groupby('Sex')['Survived'].mean())# процент выживших по полу
print(df.groupby('Pclass')['Survived'].mean()) #по классу

#графики строим
sns.barplot(x='Pclass', y='Survived', data=df)
plt.show()
sns.barplot(x='Sex', y='Survived', data=df)
plt.show()
