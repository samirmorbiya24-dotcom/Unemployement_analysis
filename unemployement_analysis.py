import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
data = pd.read_csv("Unemployment_Rate_upto_11_2020.csv")
print(data.head())
print(data.info())
print(data.isnull().sum())
data=data.dropna()
data[" Date"] = pd.to_datetime(data[" Date"])
plt.figure(figsize=(10,5))

plt.plot(data[" Date"], data[" Estimated Unemployment Rate (%)"])

plt.title("Unemployment Rate Over Time")

plt.xlabel("Date")

plt.ylabel("Unemployment Rate (%)")

plt.xticks(rotation=45)

plt.show()
plt.figure(figsize=(12,6))

sns.barplot(
    x="Region",
    y=" Estimated Unemployment Rate (%)",
    data=data
)

plt.xticks(rotation=90)

plt.title("Unemployment Rate by Region")

plt.show()
plt.figure(figsize=(10,5))

sns.lineplot(
    x=" Date",
    y=" Estimated Labour Participation Rate (%)",
    data=data
)

plt.xticks(rotation=45)

plt.show()
print(data.describe())
