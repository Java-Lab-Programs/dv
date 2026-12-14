# Experiment No: 01
# Title: Develop a Python program to read a CSV dataset into a Pandas DataFrame, handle missing values, compute summary statistics using NumPy, and generate appropriate visualizations using Matplotlib

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df = pd.read_csv("student_data.csv")
df.fillna(df.mean(numeric_only=True), inplace=True)
marks = df[["Maths", "Physics", "Chemistry"]]
print("Mean:", np.mean(marks, axis=0))
print("Median:", np.median(marks, axis=0))
print("Std Dev:", np.std(marks, axis=0))
plt.bar(marks.columns, marks.mean()); plt.title("Average Marks"); plt.show()
plt.hist(df["Maths"], bins=5, edgecolor="black"); plt.title("Maths Marks"); plt.show()
