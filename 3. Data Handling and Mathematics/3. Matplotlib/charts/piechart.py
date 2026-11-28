import matplotlib.pyplot as plt

from lineplot import subjects, student_1_marks, student_2_marks

#? pie chart

plt.pie(student_1_marks, labels=subjects, autopct="%1.1f%%", startangle=90)  #* Create a pie chart for Student 1
plt.title("Student 1 Marks Distribution")
plt.show()
