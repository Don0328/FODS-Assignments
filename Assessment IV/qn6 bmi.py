'''
Description: This program reads health data from a CSV, calculates BMI, 
and assigns a health status based on specific ranges.
'''
import pandas as pd

# 1. Read the data from the CSV file into a DataFrame
df = pd.read_csv('health_data.csv')

# 2. Add the BMI column using the formula: BMI = Weight / Height
# Note: Following the exact logic requested in the assignment brief.
df['BMI'] = df['weight'] / df['height']

# 3. Create a function to determine Health_Status based on BMI ranges
def determine_health_status(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi <= 24.9:
        return "Healthy range"
    elif 25 <= bmi <= 29.9:
        return "Overweight risk"
    elif 30 <= bmi <= 34.9:
        return "High risk of diabetes/heart disease"
    elif bmi >= 40:
        return "Critical health condition"
    else:
        # Handles any values between 35 and 39.9 not specified in brief
        return "High Risk"

# 4. Populate the Health_Status column
df['Health_Status'] = df['BMI'].apply(determine_health_status)

print("Updated Health Data with BMI and Status:")
print(df.to_string()) # to_string() ensures the whole table is visible