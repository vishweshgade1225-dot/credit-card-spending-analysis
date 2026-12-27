WITH base AS (
 SELECT period, left(period,4) AS yr, right(period,2) AS season,
 volume, accounts, low_band, mid_band, high_band,
 lag(volume,4) over w AS prev_volume, lag(accounts,4) over w AS prev_accounts,
 lag(low_band,4) over w AS prev_low, lag(mid_band,4) over w AS prev_mid,
 lag(high_band,4) over w AS prev_high
 FROM clean WINDOW w AS (ORDER BY period)
)
SELECT *, round(volume*1000.0/accounts,2) AS per_reported,
 round(100.0*(volume-prev_volume)/prev_volume,4) AS growth_pct,
 round((accounts-prev_accounts)*prev_volume/prev_accounts/100,4) AS count_bn,
 round((volume-accounts*prev_volume/prev_accounts)/100,4) AS intensity_bn
FROM base ORDER BY period
