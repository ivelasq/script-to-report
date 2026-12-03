# %% [markdown]
# # Ontario's densest places
#
# Same script. Two changes: `# %%` cell markers, and comments that are now
# **Markdown**. Quarto renders this `.py` file directly, no conversion.

# %%
#| echo: false
from great_tables import data

towny = data.pd.towny

# %% [markdown]
# ## The ten densest municipalities

# %%
densest = towny.nlargest(10, "density_2021").copy()
densest["growth"] = densest["population_2021"] / densest["population_2001"] - 1
densest[["name", "census_div", "population_2021", "density_2021", "growth"]]
