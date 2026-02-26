# ------------------- Introduction to Pandas -------------------

# Pandas is a Python library.

# Pandas is used to analyze data.

# It has functions for analyzing, cleaning, exploring, and manipulating data.

# The name "Pandas" has a reference to both "Panel Data", and "Python Data Analysis" and was created by Wes McKinney in 2008.

#----------------------------------------------------------------

# Create a DataFrame using pandas

import pandas as pd

mydata = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [24, 30, 22, 35],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston']
}

data = pd.DataFrame(mydata)

print(data)

# Check pandas version

import pandas as pd

print(pd.__version__)


# Create a Pandas Series

import pandas as pd

a = [1, 7, 2]

myvar = pd.Series(a)

print(myvar)

# Create a Pandas Series with custom index

import pandas as pd

a = [1, 7, 2]

myvar = pd.Series(a, index=["x", "y", "z"])

print(myvar)

# Create a Pandas Series from a dictionary

import pandas as pd

data = {"calories": 420, "duration": 50}

myvar = pd.Series(data)

print(myvar)

# Accessing elements in a Pandas Series

import pandas as pd

a = [1, 7, 2]

myvar = pd.Series(a, index=["x", "y", "z"])

print(myvar["y"])

# Create a DataFrame from a dictionary

import pandas as pd

data = {
    "calories": [420, 380, 390],
    "duration": [50, 40, 45],
}

myvar = pd.DataFrame(data)

print(myvar)

# Read a CSV file into a DataFrame

import pandas as pd

data = pd.read_csv('C:\Mini Project(Python)\\data.csv')

print(data)

# Read a CSV file with a custom delimiter

import pandas as pd

data = pd.read_csv("Book1.csv", delimiter='\t') # delimiter is used to seperate data by , 

print(data)

# Read a CSV file without headers

import pandas as pd

data = pd.read_csv('Book1.csv', header=None)

print(data)

# Display the first few rows of a DataFrame

import pandas as pd

data = pd.read_csv('Book1.csv')

print(data.head(3))

# Display the last few rows of a DataFrame

import pandas as pd

data = pd.read_csv('Book1.csv')

print(data.tail(2))

# Get information about a DataFrame

import pandas as pd

data = pd.read_csv('Book1.csv')

print(data.info())

# Get statistical summary of a DataFrame

import pandas as pd

data = pd.read_csv('Book1.csv')

print(data.describe())

# Sort a DataFrame by a specific column

import pandas as pd

data = pd.read_csv('Book1.csv')

sorted_data = data.sort_values(by='city')

print(sorted_data)

# Filter rows in a DataFrame

import pandas as pd

data = pd.read_csv('Book1.csv')

# filtered_data = data['salary'] < 50000 # This line is only check condition and give output in boolean values.

filtered_data = data[data['salary'] < 50000] # this line is returning only true values.

print(filtered_data)

# Select specific columns from a DataFrame

import pandas as pd

data = pd.read_csv('Book1.csv')

selected_columns = data[["salary","city"]]

print(selected_columns)

# Add a new column to a DataFrame

import pandas as pd

data = pd.read_csv('Book1.csv')

data['Passed'] = ['Pass','Pass','Fail','Pass','Fail','Pass','Pass','Fail','Pass','Fail']

print(data)

# Remove a column from a DataFrame

import pandas as pd

data = pd.read_csv('Book1.csv')

data = data.drop(columns=['id'])

print(data)


#------------------------------------- Clening Data --------------------------------------------

import csv

with open('New.csv', 'w') as file:
    writer = csv.writer(file)
    row = ['Duration', 'Date', 'Pulse', 'Maxpulse', 'Calories']
    rows = [
        [60, '2020-12-01', 110, 130, 409.1],
        [60, '2020-12-02', 117, 145, 479.0],
        [60, '2020-12-03', 103, 135, 340.0],
        [45, '2020-12-04', 109, 175, 282.4],
        [45, '2020-12-05', 117, 148, 406.0],
        [60, '2020-12-06', 102, 127, 300.0],
        [60, '2020-12-07', 110, 136, 374.0],
        [450, '2020-12-08', 104, 134, 253.3],
        [30, '2020-12-09', 109, 133, 195.1],
        [60, '2020-12-10', 98, 124, 269.0],
        [60, '2020-12-11', 103, 147, 329.3],
        [60, '2020-12-12', 100, 120, 250.7],
        [60, '2020-12-12', 100, 120, 250.7],
        [60, '2020-12-13', 106, 128, 345.3],
        [60, '2020-12-14', 104, 132, 379.3],
        [60, '2020-12-15', 98, 123, 275.0],
        [60, '2020-12-16', 98, 120, 215.2],
        [60, '2020-12-17', 100, 120, 300.0],
        [45, '2020-12-18', 90, 112, None],
        [60, '2020-12-19', 103, 123, 323.0],
        [45, '2020-12-20', 97, 125, 243.0],
        [60, '2020-12-21', 108, 131, 364.2],
        [45, None, 100, 119, 282.0],    
        [60, '2020-12-23', 130, 101, 300.0],
        [45, '2020-12-24', 105, 132, 246.0],
        [60, '2020-12-25', 102, 126, 334.5],
        [60, '2020-12-26', 100, 120, 250.0],
        [60, '2020-12-27', 92, 118, 241.0],
        [60, '2020-12-28', 103, 132, None],
        [60, '2020-12-29', 100, 132, 280.0],
        [60, '2020-12-30', 102, 129, 380.3],
        [60, '2020-12-31', 92, 115, 243.0]
]
    writer.writerow(row)
    writer.writerows(rows)
    
# Read the CSV file into a DataFrame

import pandas as pd

data = pd.read_csv('New.csv')

print(data)

# Remove rows with missing values

import pandas as pd

df = pd.read_csv('New.csv')

new_df = df.dropna()

print(new_df) 

# Fill missing values with a specific value

import pandas as pd

df = pd.read_csv('New.csv')
    
new_df = df.fillna(130)

print(new_df)


# Fill missing values in a specific column

import pandas as pd

df = pd.read_csv('New.csv')

df.fillna({"Calories": 130}, inplace=True)

print(df.to_string())

# Replace values in a column

import pandas as pd

df = pd.read_csv('New.csv')

df.replace({"Maxpulse": {130: 45}}, inplace=True)

print(df.to_string())


# Mean normalization of a column

import pandas as pd

df = pd.read_csv('New.csv')

x = df["Calories"].mean()

df.fillna({"Calories": x}, inplace=True)

print(df.to_string())


# Median normalization of a column

import pandas as pd

df = pd.read_csv('New.csv')

x = df["Calories"].median()

df.fillna({"Calories": x}, inplace=True)

print(df.to_string())


# Mode normalization of a column

import pandas as pd

df = pd.read_csv('New.csv')

x = df["Calories"].mode()[0]

df.fillna({"Calories": x}, inplace=True)

print(df.to_string())


# Remove duplicates from a DataFrame

import pandas as pd

df = pd.read_csv('New.csv')

new_df = df.drop_duplicates()

print(new_df.to_string())


# Correlation matrix of a DataFrame

import pandas as pd

df = pd.read_csv('New.csv')

print(df.corr()) 


# Plotting data from a DataFrame

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('New.csv')

df.plot()

plt.show()


# Scatter plot from a DataFrame

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('New.csv')

df.plot(kind='scatter', x='Duration', y='Calories')

plt.show()

#-------------------------------- End of Pandas.py -------------------------------------------