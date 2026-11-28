import matplotlib.pyplot as plt

from lineplot import subjects, student_1_marks, student_2_marks

#? Bar chart

plt.bar(subjects, student_1_marks, label="Student 1", color="blue", alpha=0.7)  #* Create a bar chart for Student 1, alpha sets the transparency of the bars
plt.bar(subjects, student_2_marks, label="Student 2", color="green", alpha=0.7)  #* Create a bar chart for Student 2
plt.xlabel("Subjects")              #* Set the label for the X-axis
plt.ylabel("Marks")                 #* Set the label for the Y-axis
plt.title("Student Performance Comparison")
plt.legend()                        #* Show which bar belongs to each student
plt.show()