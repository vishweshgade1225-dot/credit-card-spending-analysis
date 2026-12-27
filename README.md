# Credit card spending at large US banks

**Where did the extra $68.12 billion come from?** In Q2 2026, quarterly net card purchases crossed $1 trillion for the first time in the Philadelphia Fed series beginning in Q3 2012. The number of reported accounts grew by just over half a percent.

[Interactive dashboard](Dashboard.html) · [Power BI project](07_Power_BI/Cards.pbip) · [SQL](sql/spending.sql) · [Methods and checks](docs/Methods.md)

![Net purchases and average spending by credit score](screenshots/overview.png)

## A quarter in numbers

| Metric | Q2 2025 | Q2 2026 | Change |
|---|---:|---:|---:|
| Net purchases | $943.50B | $1,011.62B | +7.22% |
| Accounts | 595.56M | 598.75M | +0.54% |
| Purchases per reported account | $1,584.22 | $1,689.55 | +6.65% |

Holding last year's purchases per account constant, 3.19 million additional accounts explain **$5.05 billion** of growth. The higher purchase rate across the current account base explains **$63.07 billion**, or 92.6% of the increase.

![Annual change split between account count and spending rate](screenshots/drivers.png)

## What to investigate next

The three credit score groups had very different purchase levels. Average quarterly spending per active account ranged from $576.98 below 660 to $2,549.07 at 720 or above. Yet their year-over-year growth rates were within 0.03 percentage points of one another.

For a portfolio review, start with the share of accounts making purchases, purchase frequency and average transaction size. These would distinguish more people using their cards from larger baskets or more frequent purchases. The public aggregates cannot separate these explanations. An account can also change score bands between quarters.

## Explore and reproduce

1. Download the repository and open Dashboard.html locally. Switch between Quarterly trend and Growth drivers. Try Q2 2020 to see how the analysis handles a decline.
2. Open Cards.pbip from the extracted 07_Power_BI folder in Power BI Desktop and select **Refresh now**. The model contains a copy of the data. Cards and the table total show the latest quarter in the selection. Select 2025 to see all four quarters and Q4 headline values.
3. To rebuild, use a Python environment with the pinned dependencies and run the commands below from the project root. Close the Power BI project before rebuilding. The final test uses Node.js.
   
~~~sh
python -m pip install -r requirements.txt
python src/analyze.py
python src/powerbi.py
node src/test.cjs
~~~

Run [the Snowflake check](sql/snowflake.sql) with an active warehouse. It includes the 56 quarterly purchase and account observations and creates no permanent tables.

## Source and scope

Federal Reserve Bank of Philadelphia, [Large Bank Credit Card and Mortgage Data](https://www.philadelphiafed.org/surveys-and-data/large-bank-credit-card-and-mortgage-data), [Q2 2026 balances download](https://www.philadelphiafed.org/-/media/FRBP/Assets/Surveys-And-Data/Y14/2026/Q2/26Q2-CreditCardBalances.csv). See the [source FAQ](https://www.philadelphiafed.org/surveys-and-data/y14-frequently-asked-questions) for coverage. Calculations and interpretations are my own.

The release covers reporting large banks and consumer bankcards. Values are nominal USD. Net purchases exclude returns. The data describe accounts, and one person can have several. The published score averages use active accounts only. The overall ratio uses the full reported account count. It cannot be reconstructed by averaging the three score groups.
