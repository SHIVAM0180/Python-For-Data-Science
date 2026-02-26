#----------------------------- Introduction File Handling -----------------------------

# File handling is an important part of any web application.

# Python has several functions for creating, reading, updating, and deleting files.

#------------- Read(r) -----------------

f = open("demo.txt")
print(f.read())

#------------ With Statement ------------

with open ("demo.txt","r") as f:
    print(f.read(5))
    
#------------- ReadLine ----------------

with open ("demo.txt","r") as f:
    print(f.readline())
    print(f.readline())
    
#------------- Using For Loop -----------

with open ("demo.txt","r") as f:
    for i in f:
        print(i)
        
#-------------- Write(w)----------------

with open ("demofile.txt","w") as f:
    f.write("Hello This Is Python Language.")
    
#-------------- Append(a)----------------

with open ("demofile.txt","a") as f:
    f.write("\nHello This Is Python Language.")
    
#--------------- Create A New File -------------

# "X" Is Use To Create A New Txt File

f= open("First.txt","x")
    
#---------------- Delete File ----------------

import os

os.remove("First.txt")

#---------------------End of File-Handling.py---------------------