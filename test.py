import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Year": [2021, 2022, 2023],
    "Inflation": [4.7, 8.0, 4.1],
    "Unemployment": [5.4, 3.6, 3.6]
}

df = pd.DataFrame(data)
print(df)

plt.plot(df["Year"], df["Inflation"], marker='o', label="Inflation")
plt.plot(df["Year"], df["Unemployment"], marker='o', label="Unemployment")

plt.title("US Inflation vs Unemployment")
plt.xlabel("Year")
plt.ylabel("Percent")
plt.legend()
plt.show()
