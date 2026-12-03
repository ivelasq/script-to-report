# %% [markdown]
# # Ontario's densest places
#
# Same script. Two changes: `# %%` cell markers, and comments that are now
# **Markdown**. Quarto renders this `.py` file directly, no conversion.

# %%
#| echo: false
import polars as pl
from great_tables import data

towny = data.pl.towny.with_columns(
    pop_change_1996_2021_pct=pl.col("population_2021") / pl.col("population_1996") - 1,
)

# %% [markdown]
# ## The ten densest municipalities

# %%
densest = towny.sort("density_2021", descending=True).head(10)

densest.select(
    "name", "census_div", "population_2021", "density_2021", "pop_change_1996_2021_pct"
)

# %% [markdown]
# ## Population by census division

# %%
by_division = (
    towny.group_by("census_div")
    .agg(
        n=pl.len(),
        pop_2016=pl.col("population_2016").sum(),
        pop_2021=pl.col("population_2021").sum(),
    )
    .with_columns(change=pl.col("pop_2021") / pl.col("pop_2016") - 1)
    .sort("pop_2021", descending=True)
    .head(8)
)
by_division
