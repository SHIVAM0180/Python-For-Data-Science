#---------------- Indroduction Of Seaborn ----------------

# Seaborn is a powerful data visualization library in Python that is built on top of Matplotlib. 

# It provides a high-level interface for creating attractive and informative statistical graphics. 

# Seaborn is designed to make it easy to create complex visualizations with just a few lines of code, and it includes a variety of built-in themes and color palettes to enhance the aesthetics of your plots.

#------------------ Line Plot ------------------

import seaborn as sns
import matplotlib.pyplot as plt

x1 = [1, 2, 3]

y1 = [40, 20, 60]

sns.lineplot(x=x1, y=y1, color="r", marker="o", linestyle="--", linewidth=2, markersize=10,label="Line Plot",markerfacecolor="g", markeredgecolor="b", markeredgewidth=2, alpha=0.5,dashes=(5, 2))

plt.grid(color="b", linestyle=":", linewidth=1)

plt.title("Line Plot", loc="center", fontsize=16, color="m", fontweight="bold")

plt.xlabel("X-axis")

plt.ylabel("Y-axis")

plt.legend(loc="upper left", fontsize=12, title="Legend", title_fontsize=14, frameon=True, shadow=True, borderpad=1)

plt.show()

#----------------- Line Plot -----------------

import seaborn as sns
import matplotlib.pyplot as plt

x1 = sns.load_dataset("tips").head(20)

sns.lineplot(x="total_bill",y="tip",data=x1,hue="sex",style="sex",markers=["o","*"])

# legend = False Is Used To Closed Legend

# dashes = False Is Used To Closed Dashes

# palette="Accent" Is Used To Change Color Of Line

plt.grid(axis="y",color="r")

plt.title("Line Plote",loc="left",fontsize=16,color="m",fontweight="bold")

plt.xlabel("Total Bills")

plt.ylabel("Tips")

plt.show()

#---------------- Bar Plot ----------------

import seaborn as sns
import matplotlib.pyplot as plt

data = sns.load_dataset("healthexp").head(20)

sns.set_style("darkgrid")

sns.barplot(x="Year",y="Spending_USD",data=data,hue="Country",orient="v",palette="Set2",saturation=10,errcolor="r",errwidth=2,color="g")

# hue_order=["United States","Germany","Japan"] Is Used To Change The Order Of Hue.

# orient="v" Is Used To Change The Orientation Of Bar Plot Like Horizontal Or Vertical.

# palette="Set2" Is Used To Change The Color Of Bar Plot.

# saturation=0.5 Is Used To Change The Saturation Of Color.

# errcolor="r" Is Used To Change The Color Of Error Bar.

plt.show()

#------------------ Scatter Plot ----------------

import seaborn as sns
import matplotlib.pyplot as plt

data = sns.load_dataset("iris")

sns.scatterplot(x="sepal_length",y="sepal_width",data=data,hue="species",style="species",markers=["o","*","D"],palette="Set1",s=100,edgecolor="r",linewidth=2,alpha=0.5)

# palette="Set1" Is Used To Change The Color Of Scatter Plot.

# s=100 Is Used To Change The Size Of Scatter Plot.

# alpha=0.5 Is Used To Change The Transparency Of Scatter Plot.

plt.show()

#------------------- Box Plot ----------------

import seaborn as sns
import matplotlib.pyplot as plt

data = sns.load_dataset("tips")

sns.boxplot(x="day",y="total_bill",data=data,hue="day",palette="Set3",saturation=0.5,linewidth=2,showfliers=False,width=0.7,order=["Thur","Fri","Sat","Sun"],hue_order=["Thur","Fri","Sat","Sun"],notch=True)

# palette="Set3" Is Used To Change The Color Of Box Plot.

# saturation=0.5 Is Used To Change The Saturation Of Color.

# linewidth=2 Is Used To Change The Width Of Box Plot.

# showfliers=False Is Used To Hide The Outliers In Box Plot.

# width=0.5 Is Used To Change The Width Of Box Plot.

# notch=True Is Used To Create Notch In Box Plot.

plt.show()

#------------------ Violin Plot ----------------

import seaborn as sns
import matplotlib.pyplot as plt

data = sns.load_dataset("tips")

sns.violinplot(x="day",y="total_bill",data=data,hue="day",palette="dark",saturation=1.5,linewidth=2,inner="quartile",split=True,order=["Thur","Fri","Sat","Sun"],hue_order=["Thur","Fri","Sat","Sun"])

# palette="Set2" Is Used To Change The Color Of Violin Plot.

# saturation=0.5 Is Used To Change The Saturation Of Color.

# inner="quartile" Is Used To Show The Quartiles In Violin Plot.

# split=True Is Used To Split The Violin Plot.

plt.show()

#------------------ Pair Plot ------------------

import seaborn as sns
import matplotlib.pyplot as plt

data = sns.load_dataset("iris")

sns.pairplot(data=data,hue="species",palette="Set1",markers=["o","s","D"],diag_kind="kde",kind="scatter",corner=True)

# diag_kind="kde" Is Used To Change The Kind Of Plot In Diagonal.

# kind="scatter" Is Used To Change The Kind Of Plot In Off-Diagonal.

# corner=True Is Used To Show Only Lower Triangle Of Pair Plot.

plt.show()

#------------------ Count Plot ------------------

import seaborn as sns
import matplotlib.pyplot as plt

data = sns.load_dataset("titanic")

sns.countplot(x="class",data=data,hue="class",palette="Set2",saturation=0.5,edgecolor="r",linewidth=2,order=["First","Second","Third"],hue_order=["First","Second","Third"])

plt.show()

#------------------- Join Plot -------------------

import seaborn as sns
import matplotlib.pyplot as plt

data = sns.load_dataset("iris")

sns.jointplot(x="sepal_length",y="sepal_width",data=data,hue="species",palette="Set1",markers=["o","s","D"],kind="scatter",height=8,ratio=4,space=1.5)

# kind="scatter" Is Used To Change The Kind Of Plot In Joint Plot.

# height=8 Is Used To Change The Size Of Joint Plot.

# ratio=4 Is Used To Change The Ratio Of Joint Plot.

# space=0.5 Is Used To Change The Space Between Joint Plot And Marginal Plot.

plt.show()
