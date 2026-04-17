'''
This program reads health_data.csv and creates scatter plots
for various health-related relationships using Matplotlib.
'''

import pandas as pd          # pandas: for reading CSV data
import matplotlib.pyplot as plt  # matplotlib: for creating graphs

# Read the CSV file into a DataFrame
df = pd.read_csv("health_data.csv")

# Print first few rows to confirm it loaded correctly
print("Data loaded:")
print(df.head())  # .head() shows the first 5 rows

#PLOT 1: Weight vs Hight
plt.figure()  # Start a new blank figure/chart
plt.scatter(df["height"], df["weight"], color="blue")  # Scatter plot
plt.title("Weight vs Height")   # Chart title
plt.xlabel("Height (cm)")       # X-axis label
plt.ylabel("Weight (kg)")       # Y-axis label
plt.savefig("plot_weight_vs_height.png")  # Save the chart as an image
plt.show()  # Display the chart

#PLOT 2: Age vs Weight
plt.figure()
plt.scatter(df["age"], df["weight"], color="green")
plt.title("Age vs Weight")
plt.xlabel("Age (years)")
plt.ylabel("Weight (kg)")
plt.savefig("plot_age_vs_weight.png")
plt.show()

#PLOT 3: Height vs Age
plt.figure()
plt.scatter(df["age"], df["height"], color="red")
plt.title("Height vs Age")
plt.xlabel("Age (years)")
plt.ylabel("Height (cm)")
plt.savefig("plot_height_vs_age.png")
plt.show()

#PLOT 4: Gender vs Height
# For gender (text), we assign a number: Male=1, Female=0
# This lets us plot it on a number line
gender_numeric = df["gender"].map({"Male": 1, "Female": 0})
plt.figure()
plt.scatter(gender_numeric, df["height"], color="purple")
plt.title("Gender vs Height")
plt.xlabel("Gender (0=Female, 1=Male)")
plt.ylabel("Height (cm)")
plt.savefig("plot_gender_vs_height.png")
plt.show()

#PLOT 5: Gender vs Weight
plt.figure()
plt.scatter(gender_numeric, df["weight"], color="orange")
plt.title("Gender vs Weight")
plt.xlabel("Gender (0=Female, 1=Male)")
plt.ylabel("Weight (kg)")
plt.savefig("plot_gender_vs_weight.png")
plt.show()

print("All 5 plots saved as PNG images!")