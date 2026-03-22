import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("screen_time.csv")

print("Dataset:\n", df)

# Total usage per app
app_usage = df.groupby('App')['Usage_Hours'].sum()
print("\nTotal Usage per App:\n", app_usage)

# Total usage per category
category_usage = df.groupby('Category')['Usage_Hours'].sum()
print("\nTotal Usage per Category:\n", category_usage)

# Daily total usage
daily_usage = df.groupby('Date')['Usage_Hours'].sum()
print("\nDaily Usage:\n", daily_usage)

# 📊 Bar Chart (App usage)
app_usage.plot(kind='bar')
plt.title("Total Screen Time per App")
plt.ylabel("Hours")
plt.xlabel("Apps")
plt.savefig('app_usage.png')
plt.close()

# 📊 Pie Chart (Category usage)
category_usage.plot(kind='pie', autopct='%1.1f%%')
plt.title("Screen Time Distribution by Category")
plt.ylabel("")
plt.savefig('category_usage.png')
plt.close()

# 📈 Line Graph (Daily usage)
daily_usage.plot(marker='o')
plt.title("Daily Screen Time Trend")
plt.ylabel("Hours")
plt.xlabel("Date")
plt.grid()
plt.savefig('daily_usage.png')
plt.close()

# Productivity Insight
productive = category_usage.get('Productivity', 0)
entertainment = category_usage.get('Entertainment', 0) + category_usage.get('Social Media', 0)

print("\nProductivity Hours:", productive)
print("Entertainment Hours:", entertainment)

if productive > entertainment:
    print("You are productive 👍")
else:
    print("You spend more time on entertainment (Warning)")