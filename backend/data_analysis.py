import pandas as pd

# Load data
df = pd.read_csv("../data/student_satisfaction.csv")

# Handle missing values
df['satisfaction_score'] = df['satisfaction_score'].fillna(df['satisfaction_score'].mean())

# Convert data type
df['satisfaction_score'] = df['satisfaction_score'].astype(int)

# Create category feature
def categorize(score):
    if score <= 2:
        return "Low"
    elif score <= 4:
        return "Medium"
    else:
        return "High"

df['score_category'] = df['satisfaction_score'].apply(categorize)

# Key metrics
overall_avg = df['satisfaction_score'].mean()
facility_avg = df.groupby('facility')['satisfaction_score'].mean()

print("Overall Average:", overall_avg)
print("Facility Average:")
print(facility_avg)
import matplotlib.pyplot as plt

facility_avg.plot(kind='bar')
plt.title("Average Satisfaction per Facility")
plt.ylabel("Score")
plt.show()

import matplotlib.pyplot as plt

facility_avg.plot(kind='bar')
plt.title("Average Satisfaction per Facility")
plt.ylabel("Score")
plt.show()
