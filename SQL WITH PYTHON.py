# ---------------------------------- SQL WITH PYTHON ----------------------------------

import sqlite3

conn = sqlite3.connect('sybca.db')

print("Opened database successfully")

conn.execute("DROP TABLE IF EXISTS students")

conn.execute("create table students (id number primary key , name varchar(20), age number, city varchar(20))")

print("Table created successfully")

conn.execute("insert into students values (1,'Alice',20,'New York')")
conn.execute("insert into students values (2,'Bob',21,'Los Angeles')")
conn.execute("insert into students values (3,'Charlie',22,'Chicago')")
conn.execute("insert into students values (4,'David',23,'Houston')")
conn.execute("insert into students values (5,'Eve',20,'Phoenix')")

x = conn.execute("select * from students")
for i in x:
    print(i)
print("Records inserted successfully")

#----------------------------- Update -------------------------------------------------------------

conn.execute("update students set city='Germany' where id=3")

x = conn.execute("select * from students")
for i in x:
    print(i)
print("Record updated successfully")

#----------------------------- Delete --------------------------------------------------------------

conn.execute("delete from students where id=5")

print("Record updated successfully")

a = conn.execute("select * from students")
b=a.fetchall()
print(b)

#----------------------------- Display -------------------------------------------------------------

print("Emp id:",b[0][0]) 
print("Emp. name:",b[0][1]) 
print("Emp. gender:",b[0][2]) 
print("Emp. join date:", b[0][3]) 

print("Emp id:",b[1][0]) 
print("Emp. name:",b[1][1]) 
print("Emp. gender:",b[1][2]) 
print("Emp. join date:", b[1][3])  

print("Emp id:",b[2][0]) 
print("Emp. name:",b[2][1]) 
print("Emp. gender:",b[2][2]) 
print("Emp. join date:", b[2][3])  

conn.commit()

#---------------------------- Read Csv(r) ----------------------------------------------------------

import csv

with open('Book1.csv', 'r') as f:
    a=csv.reader(f,delimiter=',')
    col = next(a) # to skip header row
    print("-"*60)
    print(col)
    print("-"*60)
    
    for row in a:
        print(row[0],row[1],row[2])
         
    print("-"*60)

#---------------------------- Write Csv(w) ---------------------------------------------------------

import csv

columns = ['ID', 'Name', 'Age', 'City']

rows = [[1, 'Alice', 20, 'New York'],[2, 'Bob', 21, 'Los Angeles'],[3, 'Charlie', 22, 'Chicago'],[4, 'David', 23, 'Houston'],[5, 'Eve', 20, 'Phoenix']]

with open ('Student.csv','w') as f1:
    r1=csv.writer(f1,lineterminator="\n")
    r1.writerow(columns)
    r1.writerows(rows)
    
#---------------------------- DictReader() Function ------------------------------------------------

import csv
with open('Book1.csv','r') as f1:
    r1=csv.DictReader(f1)
    for i in r1:
        print(i)
        
#--------------------------- Access A Specifice Row ------------------------------------------------

import csv

with open('Student.csv','r') as f1:
    r1=csv.reader(f1)
    nxt = next(r1)  # to skip header row    
    for i in r1:
        if int(i[2]) > 50:
            print(i)  
            
#--------------------------- Access A Specifice Rows -----------------------------------------------

import csv

with open('Book1.csv','r') as f1:
    r1=csv.reader(f1)
    nxt = next(r1)  # to skip header row    
    for i in r1:
        if int(i[2]) > 50 and i[3]=='m':
            print(i)        

#--------------------------- Access A Specific Column ---------------------------

import csv  

with open('Book1.csv','r') as f1:
    r1=csv.reader(f1)
    nxt = next(r1)  # to skip header row    
    for i in r1:
        print(i[1])
        
#--------------------------- Append Data To CSV File ---------------------------

import csv  

with open('Student.csv','a',newline='') as f1:
    r1=csv.writer(f1)
    r1.writerow([6,'Ravi',45,'m'])
    r1.writerow([7,'Sonia',30,'f'])
    
#-----------------------------Mean()----------------------------------------------------------------

import pandas as pd 

a=[['Mahesh',67,65],['Ramesh',77,45],['Yogesh',67,45],['Pritesh',45,34], 
    ['Jitesh',56,67],['Pragnesh',67,78],['Mantresh',45,56],['Khanesh',87,89], 
    ['Antresh',44,77],['Mitesh',67,89]] 

df=pd.DataFrame(data=a,columns=['Name','Sub1','Sub2']) 

print(df) 

m=df[['Sub1','Sub2']].mean(axis=0) 
print("Mean of Sub1:",m)    

#-----------------------------Sum()-----------------------------

import pandas as pd

a=[['Mahesh',67,65],['Ramesh',77,45],['Yogesh',67,45],['Pritesh',45,34], 
    ['Jitesh',56,67],['Pragnesh',67,78],['Mantresh',45,56],['Khanesh',87,89], 
    ['Antresh',44,77],['Mitesh',67,89]]

df=pd.DataFrame(data=a,columns=['Name','Sub1','Sub2'])
print(df)

s=df[['Sub1','Sub2']].sum(axis=1)
 
print("Sum of Sub1 and Sub2:",s)

#-----------------------------Median()--------------------------------------------------------------

import pandas as pd

a=[['Mahesh',67,65],['Ramesh',77,45],['Yogesh',67,45],['Pritesh',45,34],
    ['Jitesh',56,67],['Pragnesh',67,78],['Mantresh',45,56],['Khanesh',87,89],
    ['Antresh',44,77],['Mitesh',67,89]]

df=pd.DataFrame(data=a,columns=['Name','Sub1','Sub2'],index=['a','b','c','d','e','f','g','h','i','j'])
print(df)

md=df[['Sub1','Sub2']].median(axis=0)
print("Median of Sub1 and Sub2:",md)

#-----------------------------Mode()----------------------------------------------------------------

import pandas as pd

a=[['Mahesh',67,65],['Ramesh',77,45],['Yogesh',67,45],['Pritesh',45,34],
    ['Jitesh',56,67],['Pragnesh',67,78],['Mantresh',45,56],['Khanesh',87,89],
    ['Antresh',44,77],['Mitesh',67,89]]

df=pd.DataFrame(data=a,columns=['Name','Sub1','Sub2'],index=['a','b','c','d','e','f','g','h','i','j'])
print(df)

md=df[['Sub1','Sub2']].mode()
print("Mode of Sub1 and Sub2:",md)

#-----------------------------Standard Deviation()--------------------------------------------------

import pandas as pd

a=[['Mahesh',67,65],['Ramesh',77,45],['Yogesh',67,45],['Pritesh',45,34],
    ['Jitesh',56,67],['Pragnesh',67,78],['Mantresh',45,56],['Khanesh',87,89],
    ['Antresh',44,77],['Mitesh',67,89]]

df=pd.DataFrame(data=a,columns=['Name','Sub1','Sub2'],index=['a','b','c','d','e','f','g','h','i','j'])
print(df)

sd=df[['Sub1','Sub2']].std()
print("Standard Deviation of Sub1 and Sub2:",sd)

#----------------------------- Variance() -----------------------------

import pandas as pd

a=[['Mahesh',67,65],['Ramesh',77,45],['Yogesh',67,45],['Pritesh',45,34],
    ['Jitesh',56,67],['Pragnesh',67,78],['Mantresh',45,56],['Khanesh',87,89],
    ['Antresh',44,77],['Mitesh',67,89]]

df=pd.DataFrame(data=a,columns=['Name','Sub1','Sub2'],index=['a','b','c','d','e','f','g','h','i','j'])
print(df)

var=df[['Sub1','Sub2']].var()   
print("Variance of Sub1 and Sub2:",var)

#---------------------------------------- End Of DB-Python.py ----------------------------------------