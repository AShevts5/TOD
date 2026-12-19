import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('Student_Performance.csv', escapechar = '`', low_memory=False)
print(df.head())
print(df.iloc[100])

print(df[5:10])
print(df.tail())
print(df.rename(columns={'Hours Studied':'Study'}))
print(df['Performance Index'].value_counts(sort=False))
print(df.describe(include = 'all'))
print(df.dropna())

cols = df.columns[:30]
colors = ['#ff0000', '#00ff33']
sns.heatmap(df[cols].isnull(), cmap=sns.color_palette(colors))
plt.show()

print(df['Hours Studied'].hist(bins=20))
plt.title('Распределение часов учёбы')
plt.xlabel('Часы')
plt.ylabel('Количество студентов')
plt.show()


print(df[df['Hours Studied'] == 7])

print(df[(df['Hours Studied'] == 7) & (df['Performance Index'] > 95)])

new_frame = df[(df['Hours Studied'] == 7) & (df['Performance Index'] > 95)]
print(new_frame)

new_frame0 = df.drop('Hours Studied', axis=1)
print(new_frame0.head())

new_frame1 = df.drop(labels = [2], axis = 0)
print(new_frame1.head())

df.to_csv('Edit_Student_Performance.csv')
