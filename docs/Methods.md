# Analytical brief and data dictionary

A portfolio manager wants to know how much of annual purchase growth would remain if spending per reported account stayed at its prior-year level. Compare the same quarter each year to reduce seasonal distortion. Track changes in the mix of reporting banks and inflation separately before interpreting these changes as household behavior.

## Source to model

The cards.csv snapshot contains four non-observation lines after 56 quarterly records. The parser checks that footer lines carry no data, removes currency symbols and thousands separators, and validates the complete ordered quarter sequence. No missing or duplicate quarters were found. Only the five required numeric fields are selected. No account-level records are available.

| Field in results/history.csv | Stored unit or definition |
|---|---|
| period, yr, season | Calendar year and quarter, year, quarter label |
| volume | Net purchases in hundredths of a billion USD |
| accounts | Reported accounts in hundredths of a million |
| low_band, mid_band, high_band | Average purchases in cents per active account for scores below 660, 660 through 719, and 720 or higher |
| prev_ fields | Value four quarters earlier, unavailable for the first year |
| per_reported | USD per reported account, calculated as 1000 times volume divided by accounts |
| growth_pct | Year-over-year percentage change in purchase volume |
| count_bn | Change in account count times prior purchases per account, in billions USD |
| intensity_bn | Current accounts times change in purchases per account, in billions USD |

The second effect includes the interaction between count and rate. The split is an arithmetic convention. It cannot establish causation or isolate spending by new accounts. Changes use unrounded ratios calculated from published values.

## Verification

- Python checked continuity, positivity and numeric precision. DuckDB matched pandas annual growth calculations across all 52 comparable periods. Both effects summed to the observed change within $0.00011B after rounding.
- Snowflake calculated 52 comparisons from inline aggregate values. The four most recent rows matched the local purchase, account and contribution results.
- Power BI Desktop showed 598.75 million accounts and 7.22% purchase growth. The 2025 selection showed Q4 purchases of $982.76 billion and 5.50% growth. The model uses only the 52 quarters with prior-year data. The first four supply comparison values. Automatic card abbreviation can show 1.01K in billions. The table gives the exact value.
- Both HTML views were inspected at Q2 2026. The script test checks all 104 selections for purchase totals, invalid numbers and bar counts.

Source SHA-256 for cards.csv is 5A272E62830AF7C7E8166492CC7914E5E87C7B653321EEC29A911FD08A5EB047.
