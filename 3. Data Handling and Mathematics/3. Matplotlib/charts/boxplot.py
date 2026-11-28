import matplotlib.pyplot as plt

from lineplot import subjects, student_1_marks, student_2_marks

#? boxplot : Understand data spread, quartiles (Q1, Q2, Q3), and outliers.
plt.boxplot([student_1_marks, student_2_marks], labels=["Student 1", "Student 2"])  #* Create a boxplot for both students
plt.xlabel("Students")              #* Set the label for the X-axis
plt.ylabel("Marks")                 #* Set the label for the Y-axis
plt.title("Student Performance Comparison")
plt.show()
