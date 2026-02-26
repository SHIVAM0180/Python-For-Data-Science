# ----------------------------- Instroduction To Json -----------------------------

# JSON module in python

# JSON stands for JavaScript Object Notation.

# JSON is a syntax for storing and exchanging data.

# JSON is text, written with JavaScript object notation.

#--------------------------------------------------------------

#using dumps() method convert python dictionary to json string

import json

data = {
    "name": "Shivam",
    "age": 20,
    "course": "BCA"
}

json_data = json.dumps(data)

print(json_data)

print(type(json_data))

#--------------------------------------------------------------

#using loads() method convert json string to python dictionary

import json

json_data = '{"name": "Shivam", "age": 20}'

py_data = json.loads(json_data)

print(py_data)

print(type(py_data))

#--------------------------------------------------------------

#using dump() method to write json data to a file and load() method to read json data from a file

import json

data = {
    "name": "Shivam",
    "age": 20,
    "course": "BCA"
}

with open("student.json", "w") as file:
    json.dump(data, file)

#--------------------------------------------------------------

#using load() method to read json data from a file

import json
    
with open("student.json", "r") as file:
    py_data = json.load(file)
    print(py_data)
    
#---------------------------------------------------------------

import json

student_data = {
    "name" : "Shivam",
    "Rno" : 31,
    "Marks" : 99
} 

f = open("Student.json","w")

data = json.dumps(student_data,indent=4)

f.write(data)

#---------------------------- End Of Json ----------------------------------

print("Hello,git")