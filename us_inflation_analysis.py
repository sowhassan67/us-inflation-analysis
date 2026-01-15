import pandas as pd
import matplotlib.pyplot as plt

# Inflation (CPI)
cpi_url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCSL"
cpi = pd.read_csv(cpi_url)
cpi["observation_date"] = pd.to_datetime(cpi["observation_date"])
cpi["Inflation"] = cpi["CPIAUCSL"].pct_change() * 100

# Unemployment
unemp_url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=UNRATE"
unemp = pd.read_csv(unemp_url)
unemp["observation_date"] = pd.to_datetime(unemp["observation_date"])

# Merge datasets
df = pd.merge(
    cpi[["observation_date", "Inflation"]],
    unemp,
    on="observation_date",
    how="inner"
)

# Save merged data
df.to_csv("inflation_unemployment_data.csv", index=False)

# Plot
plt.plot(df["observation_date"], df["Inflation"], label="Inflation")
plt.plot(df["observation_date"], df["UNRATE"], label="Unemployment")

plt.title("US Inflation vs Unemployment")
plt.xlabel("Year")
plt.ylabel("Percent")
plt.legend()
plt.savefig("inflation_vs_unemployment.png", dpi=300)
plt.show()
