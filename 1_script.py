# Stage 1: a perfectly good Python script.
# Run it, squint at the terminal, copy numbers into an email. Sound familiar?
from great_tables import data

towny = data.pd.towny

# Ten densest municipalities in Ontario (2021)
densest = towny.nlargest(10, "density_2021").copy()
densest["growth"] = densest["population_2021"] / densest["population_2001"] - 1

print(densest[["name", "census_div", "population_2021", "density_2021", "growth"]])

# Population by census division
by_div = (
    towny.groupby("census_div")[["population_1996", "population_2021"]]
    .sum()
    .assign(growth=lambda d: d["population_2021"] / d["population_1996"] - 1)
    .sort_values("population_2021", ascending=False)
    .head(8)
)
print(by_div)
