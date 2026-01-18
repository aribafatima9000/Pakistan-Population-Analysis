import pandas as pd

# Sample population data (in millions)
data = {
    "Province": ["Punjab", "Sindh", "KPK", "Balochistan", "Islamabad"],
    "Population_2017": [110, 48, 30, 12, 2],
    "Population_2023": [127, 55, 36, 14, 2.4]
}

df = pd.DataFrame(data)
print(df)

print(df.shape)
print(df.columns)
print(df.info())
province_population = df[["Province", "Population_2023"]]
print("\nProvince-wise Population (2023):\n")
print(province_population)
df["Growth_Rate_%"] = ((df["Population_2023"] - df["Population_2017"]) 
                       / df["Population_2017"]) * 100

print("\nPopulation Growth Rate (%):\n")
print(df[["Province", "Growth_Rate_%"]])
highest_population = df.loc[df["Population_2023"].idxmax()]
print("\nHighest Population Province (2023):\n")
print(highest_population)
fastest_growth = df.loc[df["Growth_Rate_%"].idxmax()]
print("\nFastest Growing Province:\n")
print(fastest_growth)
