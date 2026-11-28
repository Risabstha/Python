import matplotlib.pyplot as plt

from lineplot import subjects, student_1_marks, student_2_marks



#? Scatter plot

plt.scatter(subjects, student_1_marks, label="Student 1", color="blue", marker="o")  #* Create a scatter plot for Student 1
plt.scatter(subjects, student_2_marks, label="Student 2", color="red", marker="s")  #* Create a scatter plot for Student 2
plt.xlabel("Subjects")              #* Set the label for the X-axis 
plt.ylabel("Marks")                 #* Set the label for the Y-axis
plt.title("Student Performance Comparison")
plt.legend()                        #* Show which points belong to each student
plt.show()
