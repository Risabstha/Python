import matplotlib.pyplot as plt

from lineplot import subjects, student_1_marks, student_2_marks


#? Histogram : Understand the distribution of numerical data.

plt.hist(student_1_marks, bins=5, alpha=0.7, label="Student 1", color="blue")  #* Create a histogram for Student 1
plt.hist(student_2_marks, bins=5, alpha=0.7, label="Student 2", color="green")  #* Create a histogram for Student 2
plt.xlabel("Marks")                 #* Set the label for the X-axis
plt.ylabel("Frequency")             #* Set the label for the Y-axis
plt.title("Marks Distribution")
plt.legend()                        #* Show which histogram belongs to each student
plt.show()  
