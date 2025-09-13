import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "Age": [20, 25, 23, 22, 21],
    "Marks": [85, 90, 78, 88, 92]
}

df = pd.DataFrame(data)
print("Original Data:\n", df)

print("\nNames:\n", df["Name"])

print("\nStudents older than 22:\n", df[df["Age"] > 22])

df["Grade"] = ["B", "A", "C", "B", "A"]
print("\nData with new column:\n", df)

df.loc[df["Marks"] < 80, "Grade"] = "D"
print("\nUpdated Grades:\n", df)

print("\nSorted by Marks:\n", df.sort_values(by="Marks", ascending=False))

print("\nAverage Marks by Grade:\n", df.groupby("Grade")["Marks"].mean())

df = df.drop("Age", axis=1)
print("\nData after dropping Age column:\n", df)
