import matplotlib.pyplot as plt


subjects = ["Math", "Science", "English", "Computer", "Physics"]
student_1_marks = [85, 90, 75, 95, 80]
student_2_marks = [78, 88, 82, 91, 86]


#? Line chart

#? Create a line plot, First argument → X-axis values (subjects), Second argument → Y-axis values (marks).
#! We are using multiple line plots to compare the performance of two students across different subjects. Each call to plt.plot() adds a new line to the same chart, allowing for a clear visual comparison of their marks. The markers help distinguish the data points for each student, and the legend provides context for which line corresponds to which student.
if __name__ == "__main__":          #* This ensures that the code block runs only when the script is executed directly, not when imported as a module.
    plt.plot(subjects, student_1_marks, marker="o", label="Student 1")      #* marker="o" adds circular markers to the data points, label is used for the legend
    plt.plot(subjects, student_2_marks, marker="s", label="Student 2")      #* marker="s" adds square markers to the data points
    plt.xlabel("Subjects")              #* Set the label for the X-axis
    plt.ylabel("Marks")                 #* Set the label for the Y-axis
    plt.title("Student Performance Comparison")
    plt.legend()                        #* Show which line belongs to each student
    #? Both calls (plt.plot) happen before plt.show() and neither creates a new chart, so both lines appear together. The subjects values provide the shared x-axis; each student’s marks provide their own y-values.
    plt.show()      