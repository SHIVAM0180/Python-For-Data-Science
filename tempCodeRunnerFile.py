import pandas as pd
a=[['Mahesh',67,65],['Ramesh',77,45],['Yogesh',67,45],['Pritesh',45,34],
    ['Jitesh',56,67],['Pragnesh',67,78],['Mantresh',45,56],['Khanesh',87,89],
    ['Antresh',44,77],['Mitesh',67,89]]

df=pd.DataFrame(data=a,columns=['Name','Sub1','Sub2'],index=['a','b','c','d','e','f','g','h','i','j'])
print(df)

sd=df[['Sub1','Sub2']].std()
print("Standard Deviation of Sub1 and Sub2:",sd)