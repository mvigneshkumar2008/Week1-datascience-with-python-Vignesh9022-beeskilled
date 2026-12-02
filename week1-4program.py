#Create a pandas DataFrame manually
import pandas as pd

data = {
    'Name': ['Arun', 'Bala', 'Kumar'],
    'Age': [20, 21, 22],
    'Marks': [80, 90, 85]
}

df = pd.DataFrame(data)

print(df)


#Handle missing values with fillna().
import pandas as pd

data = {
    'Name': ['Arun', 'Bala', 'Kumar'],
    'Marks': [80, None, 90]
}

df = pd.DataFrame(data)

df['Marks'] = df['Marks'].fillna(0)

print(df)



#Sort DataFrame by a column.
import pandas as pd

data = {
    'Name': ['Arun', 'Bala', 'Kumar'],
    'Marks': [80, 90, 70]
}

df = pd.DataFrame(data)

result = df.sort_values(by='Marks')

print(result)



#Find mean, median, mode of numeric columns.
import pandas as pd

data = {
    'Marks': [80, 90, 80, 70, 90]
}

df = pd.DataFrame(data)

print("Mean:", df['Marks'].mean())
print("Median:", df['Marks'].median())
print("Mode:", df['Marks'].mode()[0])
