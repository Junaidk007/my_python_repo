import pandas as pd

dataset = pd.read_csv('Pandas\Titanic-Dataset.csv')

print(dataset)

print(dataset.describe())

print(dataset.isnull())

print(dataset.isnull().sum())

missing_values = dataset.isnull().sum()

print(missing_values)

print(dataset.shape)

dataset.dropna(inplace=True)

print(dataset.shape)

print(dataset['Age'],'\n')

print(dataset[['Name', 'Age', 'Sex']],'\n')

print(dataset.columns)

