The US official poverty rate fell to 10.2% in 2025, the lowest since the Census Bureau's records begin in 1959, when it was 22.4%. That year 34.5 million Americans lived below the poverty line, against 39.5 million in 1959 in a population half the size. This dataset gives the poverty rate and the number of people in poverty every year since 1959, for everyone and by race and Hispanic origin, from the US Census Bureau.

## What stands out

- **Poverty halved from 1959 to 1973 and then stalled for more than 40 years**: from 22.4% to 11.1%, then between 11% and 15.2% every year until it first fell below 11% in 2019. It peaked at 15.2% in 1983 and 15.1% in 2010.
- **Black poverty has fallen from more than half to about one in six**: 55.1% of Black Americans were poor in 1959 and 17.3% of those reporting Black as their only race in 2025 (Census changed its race categories in 2002), still more than twice the rate for non-Hispanic white Americans (7.5%).
- **Hispanic poverty is at a record low**: 13.9% in 2025, against 22.8% when the series for Hispanic Americans began in 1972.

## Data

- `data/us-poverty-rate.csv`: one row per group and year since 1959: all people, people in poverty (thousands) and the poverty rate (per cent), and the same for people in families, people in families headed by a woman with no spouse present, and unrelated individuals (people not living with relatives). Groups are everyone ("All Races") and each race or Hispanic-origin group Census reports.

The official poverty measure compares a family's pre-tax cash income with a threshold set by family size and make-up; it leaves out taxes, tax credits and non-cash benefits such as food stamps. Census changed its race categories in 2002, when people could first report more than one race, so groups named "Alone" or "Alone or in Combination" start in 2002 and the older single-race groups end in 2001. Series for some groups start later than 1959 (Hispanic in 1972, non-Hispanic white in 1973, Asian and Pacific Islander in 1987). For 2013 and 2017, when the survey changed, Census gives two estimates; version 1 is the one comparable with later years. Census marks other method changes with footnotes, whose numbers are kept with each row. Estimates Census does not show (marked N) are left blank.

## Source and licence

US Census Bureau, Current Population Survey, Annual Social and Economic Supplements: [Historical Poverty Tables: People and Families, 1959 to 2025](https://www.census.gov/data/tables/time-series/demo/income-poverty/historical-poverty-people.html), table 2: Poverty Status of People by Family Relationship, Race, and Hispanic Origin. As a work of the US federal government the data are in the public domain (17 USC 105); Census [asks to be cited](https://www.census.gov/about/policies/citation.html).

## Upkeep

Updated annually. Census publishes the year's poverty figures each September; a GitHub Actions job checks monthly, rebuilds the file with `python3 scripts/build.py` (it needs openpyxl), runs a data check (no empty, shrunken or reshaped file, no lost rows) and commits to the main branch if it passes. The figures quoted above are for 2025.
