# Stage 1: a perfectly good Python script.
# Run it, squint at the terminal, copy numbers into an email. Sound familiar?
import polars as pl
from great_tables import data

towny = data.pl.towny.with_columns(
    pop_change_1996_2021_pct=pl.col("population_2021") / pl.col("population_1996") - 1,
)

# Ten densest municipalities in Ontario (2021)
densest = towny.sort("density_2021", descending=True).head(10)

print(
    densest.select(
        "name", "census_div", "population_2021", "density_2021", "pop_change_1996_2021_pct"
    )
)

# Population by census division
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
print(by_division)
