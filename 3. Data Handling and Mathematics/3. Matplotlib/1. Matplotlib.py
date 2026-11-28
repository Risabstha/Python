"""
    Matplotlib is a Python library used for data visualization. 
    It allows us to represent data graphically using charts, plots, and graphs.
    
    It is widely used in data analysis, scientific research, and machine learning to create informative and visually appealing plots.
    *Charts and plots: Matplotlib provides various types of charts and plots to visualize data, including:
            - Line graphs
            - Bar charts
            - Scatter plots
            - Histograms
            - Pie charts
            - Subplots
            
    * Mathematical function visualization: You can visualize mathematical functions using NumPy and Matplotlib.
    * 3D plotting: Matplotlib supports 3D plotting, allowing you to create three-dimensional visualizations of data.
    * Matplotlib can also display images but cv2 from openCV is more efficient for image processing and manipulation.
"""

"""
python -m pip install matplotlib


import matplotlib

print(matplotlib.__version__)       #* Check the version of matplotlib

"""

#? matplotlib is the main library.
#? pyplot provides functions to create and customize plots.
#? plt is the commonly used alias.

import matplotlib.pyplot as plt
import numpy as np

subjects = ["Math", "Science", "English", "Computer", "Physics"]
student_1_marks = [85, 90, 75, 95, 80]
student_2_marks = [78, 88, 82, 91, 86]


#? Line chart

#? Create a line plot, First argument → X-axis values (subjects), Second argument → Y-axis values (marks).
plt.plot(subjects, student_1_marks, marker="o", label="Student 1")      #* marker="o" adds circular markers to the data points, label is used for the legend
plt.plot(subjects, student_2_marks, marker="s", label="Student 2")      #* marker="s" adds square markers to the data points
plt.xlabel("Subjects")              #* Set the label for the X-axis
plt.ylabel("Marks")                 #* Set the label for the Y-axis
plt.title("Student Performance Comparison")
plt.legend()                        #* Show which line belongs to each student
#? Both calls (plt.plot) happen before plt.show() and neither creates a new chart, so both lines appear together. The subjects values provide the shared x-axis; each student’s marks provide their own y-values.
plt.show()               


#? Bar chart

plt.bar(subjects, student_1_marks, label="Student 1", color="blue", alpha=0.7)  #* Create a bar chart for Student 1, alpha sets the transparency of the bars
plt.bar(subjects, student_2_marks, label="Student 2", color="green", alpha=0.7)  #* Create a bar chart for Student 2
plt.xlabel("Subjects")              #* Set the label for the X-axis
plt.ylabel("Marks")                 #* Set the label for the Y-axis
plt.title("Student Performance Comparison")
plt.legend()                        #* Show which bar belongs to each student
plt.show()


#? Scatter plot

plt.scatter(subjects, student_1_marks, label="Student 1", color="blue", marker="o")  #* Create a scatter plot for Student 1
plt.scatter(subjects, student_2_marks, label="Student 2", color="red", marker="s")  #* Create a scatter plot for Student 2
plt.xlabel("Subjects")              #* Set the label for the X-axis 
plt.ylabel("Marks")                 #* Set the label for the Y-axis
plt.title("Student Performance Comparison")
plt.legend()                        #* Show which points belong to each student
plt.show()


#? Histogram : Understand the distribution of numerical data.

plt.hist(student_1_marks, bins=5, alpha=0.7, label="Student 1", color="blue")  #* Create a histogram for Student 1
plt.hist(student_2_marks, bins=5, alpha=0.7, label="Student 2", color="green")  #* Create a histogram for Student 2
plt.xlabel("Marks")                 #* Set the label for the X-axis
plt.ylabel("Frequency")             #* Set the label for the Y-axis
plt.title("Marks Distribution")
plt.legend()                        #* Show which histogram belongs to each student
plt.show()  


#? pie chart

plt.pie(student_1_marks, labels=subjects, autopct="%1.1f%%", startangle=90)  #* Create a pie chart for Student 1
plt.title("Student 1 Marks Distribution")
plt.show()



#? boxplot : Understand data spread, quartiles (Q1, Q2, Q3), and outliers.
plt.boxplot([student_1_marks, student_2_marks], labels=["Student 1", "Student 2"])  #* Create a boxplot for both students
plt.xlabel("Students")              #* Set the label for the X-axis
plt.ylabel("Marks")                 #* Set the label for the Y-axis
plt.title("Student Performance Comparison")
plt.show()




#? Mathematical function visualization : You can visualize mathematical functions using NumPy and Matplotlib.

x = np.linespace(-10, 10, 40)  #* Generate 100 points between -10 and 10

y = np.sin(x)  #* Calculate the sine of each point

plt.plot(x, y, label="Sine Function", color="blue")  #* Create a line plot for the sine function
plt.xlabel("X-axis")              #* Set the label for the X-axis
plt.ylabel("Y-axis")                 #* Set the label for the Y-axis
plt.title("Sine Function Visualization")
plt.legend()                        #* Show the legend
plt.show()