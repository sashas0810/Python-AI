import pandas as pd
marks = pd.Series([85, 91, 78, 88, 95], index=["A", "B", "C", "D", "E"])
print("-----Pandas Series-----")
print(marks)
data = {
    "Roll no": ["101", "102", "103", "!04", "!05"],
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Department": ["IT", "Computer", "Mechanical", "Electrical", "Civil"],
    "Marks": [85, 91, 78, 88, 95]
}

df = pd.DataFrame(data)
print("\n-----DataFrame-----")
print(df)
print("\nAverage Marks:", round(df["Marks"].mean(), 2))

print("\nStudents scoring above 85:")
print(df[df["Marks"] > 85])