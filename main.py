import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('iris.csv')

# Group by species and calculate mean
grouped = df.groupby("species")[["sepal_length", "petal_length"]].mean()

plt.figure(figsize=(10, 6))

x = range(len(grouped))      # positions for species
width = 0.35                 # width of each bar

plt.bar([p - width/2 for p in x], grouped["sepal_length"],
        width=width, label="Sepal Length")

plt.bar([p + width/2 for p in x], grouped["petal_length"],
        width=width, label="Petal Length")

# Labels
plt.xticks(x, grouped.index)
plt.xlabel("Species")
plt.ylabel("Length (cm)")
plt.title("Comparison of Sepal vs Petal Length for Each Species")
plt.legend()


plt.show()