import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler

# Load Dataset
url = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
df = pd.read_csv(url)

# Handle Missing Values
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])
df = df.drop(columns=['Cabin'])

# Drop Unnecessary Columns
df = df.drop(columns=['PassengerId', 'Name', 'Ticket'])

# Convert Categorical Columns
df = pd.get_dummies(df, columns=['Sex', 'Embarked'], drop_first=True)

# Remove Duplicates
df = df.drop_duplicates()

# Feature Scaling
scaler = MinMaxScaler()
df[['Age', 'Fare']] = scaler.fit_transform(df[['Age', 'Fare']])

# Save Cleaned Data
df.to_csv('cleaned_data.csv', index=False)

print("✅ Data cleaned and saved as 'cleaned_data.csv'")
