#---------------------Introduction to Matplotlib Library-----------------------

# Matplotlib is a low level graph plotting library in python that serves as a visualization utility.

# Matplotlib was created by John D. Hunter.

# Matplotlib is open source and we can use it freely.

#--------------------- Plot ------------------------------------

import matplotlib.pyplot as plt

x=[1,2,3,4,5]
y=[7,5,6,3,2]

font1={"family" : "serif","color" : "red","size" :20}

plt.xlabel("Number",fontdict=font1)

plt.ylabel("Marks")

plt.grid(axis="x",color="red",linewidth=30)

plt.title("Marks Graph",loc="left")

plt.plot(x,marker="o",color="k",ms=20,mec="k",mfc="r") #ms=marker size, mec=marker edge color, mfc=marker face color

plt.plot(y,marker="o",color="k",ms=20,mec="k",mfc="r")

plt.show() 

#-------------------- Sub Plot -------------------------------------

import matplotlib.pyplot as plt

#plot 1:
x =[0, 1, 2, 3]
y =[3, 8, 1, 10]

plt.subplot(2, 1, 1)
plt.plot(x,y)

#plot 2:
x = [0, 1, 2, 3]
y = [10, 20, 30, 40]

plt.subplot(1, 2, 2)
plt.plot(x,y)

plt.show()

#------------------- Scatter Plot -----------------------------------------------------------------------------------

import matplotlib.pyplot as plt

x = [5,7,8,7,2,17,2,9,4,11,12,9,6]

y = [99,86,87,88,111,86,103,87,94,78,77,85,86]

colors = ["red","green","blue","yellow","pink","black","orange","purple","beige","brown","gray","cyan","magenta"]

plt.scatter(x, y, c=colors) #c is used to set color of points

plt.show()

#------------------ Bar Graph ---------------------------------

import matplotlib.pyplot as plt

x = ["A", "B", "C", "D"]

y = [3, 8, 1, 10]

plt.bar(x,y,color="red",width=0.5,edgecolor="black",linewidth=2) #width is used to set width of bars, edgecolor is used to set color of bar edges, linewidth is used to set width of bar edges

plt.show()

#------------------- Histograms -------------------------------

import matplotlib.pyplot as plt

x =[170,190,220,250]

plt.hist(x,bins=[150,200,250,300],color="blue",edgecolor="black",linewidth=1) #bins is used to set the range of values for each bar

plt.show() 

#------------------ Pie Chart ----------------------------------

import matplotlib.pyplot as plt

y =[35, 25, 25, 15]

mylabels = ["Apples", "Bananas", "Cherries", "Dates"]

plt.pie(y, labels = mylabels,startangle = 180,shadow=True,explode = (0.1, 0, 0, 0),autopct = '%1.1f%%') #startangle is used to set the starting angle of the pie chart, shadow is used to add shadow to the pie chart, explode is used to separate a slice from the pie chart, autopct is used to display the percentage value on the pie chart

plt.legend(title = "Four Fruits") 

plt.show() 

#------------------ Save Plot As A File ------------------------

import matplotlib.pyplot as plt
x=[1,2,3,4,5]
y=[7,5,6,3,2]

plt.plot(x,y)

plt.savefig('plot.png') #savefig is used to save the plot as a file

plt.show()

#------------------ Clear Figure -------------------------------

import matplotlib.pyplot as plt

x=[1,2,3,4,5]
y=[7,5,6,3,2]

plt.plot(x,y)

plt.clf()  # Clear figure #clf is used to clear the current figure

plt.show()

#------------------ Close Figure -------------------------------

import matplotlib.pyplot as plt

x=[1,2,3,4,5]
y=[7,5,6,3,2]

plt.plot(x,y)

plt.close()  # Close figure

plt.show()

#------------------ Matplotlib Versions ------------------------

import matplotlib

print(matplotlib.__version__)

#------------------------------End of Matplotlib.py-----------------------------------