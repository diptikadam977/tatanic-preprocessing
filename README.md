# Titanic Dataset Cleaning Script

## Overview

`task_1.py` script Titanic dataset ko clean karta hai. Isme data preprocessing ke steps hain, jaise missing values handle karna, unnecessary columns hataana, categorical columns ko numeric banana, duplicates remove karna, aur feature scaling karna.

## Steps Explained

1. **Dataset Load karna:**  
   Titanic dataset ko online source se load kiya jaata hai.

2. **Missing Values Handle karna:**  
   - `Age` ki missing values ko uski mean se fill kiya jaata hai.
   - `Embarked` ki missing values ko mode (most frequent value) se fill kiya jaata hai.
   - `Cabin` column ko hata diya jaata hai kyunki isme kaafi missing values hoti hain.

3. **Unnecessary Columns Drop karna:**  
   - `PassengerId`, `Name`, aur `Ticket` columns ko drop kiya jaata hai.

4. **Categorical Columns Encode karna:**  
   - `Sex` aur `Embarked` columns ko one-hot encoding se numeric banaya jaata hai.

5. **Duplicates Remove karna:**  
   - Duplicate rows ko remove kiya jaata hai.

6. **Feature Scaling:**  
   - `Age` aur `Fare` columns ko Min-Max scaling se 0-1 range me convert kiya jaata hai.

7. **Cleaned Data Save karna:**  
   - Cleaned data ko `cleaned_data.csv` file me save kiya jaata hai.

## Output

Script run karne ke baad, cleaned data `cleaned_data.csv` file