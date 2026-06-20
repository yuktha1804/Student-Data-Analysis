import pandas as pd

# Load CSV
df = pd.read_csv("students.csv")

# Display dataset
print("Original Dataset:")
print(df)

# Cleaning
df = df.drop_duplicates()

# Filtering
cse_students = df[df["Department"] == "CSE"]

print("\nCSE Students:")
print(cse_students)

# Grouping
average_marks = df.groupby("Department")["Marks"].mean()

print("\nAverage Marks by Department:")
print(average_marks)

# Insights
top_student = df.loc[df["Marks"].idxmax()]

print("\nTop Student:")
print(top_student)