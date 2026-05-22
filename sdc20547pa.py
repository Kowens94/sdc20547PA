# Print student ID
print("kenowe0432")

import pandas as pd
import matplotlib.pyplot as plt

# Two lists: one for student names, one for their class subjects
students = [['Jack', 'Sam', 'Will', 'Braxton', 'Tone', 'Tony', 'Toni', 'Kenneth', 'Al', 'Jayden'], ['Math','Science','Science','Math','Math','Math','Science','Science','Science','Math']]

# Create a MultiIndex using the two lists (Students and Classes)
index = pd.MultiIndex.from_arrays(students, names=('Students', 'Classes'))

# Create a DataFrame with scores and apply the MultiIndex
df = pd.DataFrame({'Scores': [98,96,87,78,100,84,100,92,93,95]}, index=index)

# Group the DataFrame by class and calculate the average score for each class
averageScore = df.groupby(by=["Classes"]).mean()

# Plot the average scores as a bar graph
averageScore['Scores'].plot(kind='bar')

# Label the x-axis
plt.xlabel("Average Score")

# Keep x‑axis labels horizontal
plt.xticks(rotation=0)

# Add a title to the graph
plt.title("kenowe0432 Grouped Data Bar Graph 1")

# Display the graph
plt.show()
