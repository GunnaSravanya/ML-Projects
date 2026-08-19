import pandas as pd

# Loding and Understanding the dataset
df = pd.read_csv("data/dataset.csv")
# Shape gives no of rows and columns in the dataset
print(df.shape)
# first 5 rows of dataset
print(df.head())
#last 5 rows of dataset
print(df.tail())
#datatypes and missing values
print(df.info())
#misiing values in each column
print(df.isnull().sum())
#stastical summary
print(df.describe())
#datatype of every column
print(df.dtypes)
