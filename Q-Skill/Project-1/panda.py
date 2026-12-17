import pandas as pd
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("students.csv")

print(df)
print(df.head())       
print(df.tail())       
print(df.info())       
print(df.describe())   

average = df["Marks"].mean()

print("Average marks:", average)

print(df["Marks"].mean())
print(df["Marks"].max())
print(df["Marks"].min())
print(df["Marks"].sum())


plt.bar(df["Name"], df["Marks"])

plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks")

plt.show()


plt.scatter(df["Attendance"], df["Marks"])

plt.xlabel("Attendance")
plt.ylabel("Marks")
plt.title("Attendance vs Marks")

plt.show()

correlation = df[["Marks", "Attendance"]].corr()

plt.imshow(correlation, cmap="coolwarm")

plt.colorbar()

plt.xticks([0, 1], ["Marks", "Attendance"])
plt.yticks([0, 1], ["Marks", "Attendance"])

plt.title("Correlation Heatmap")

plt.show()