# Measuring relative sea-level change

A tide gauge measures the height of the water relative to a local vertical datum tied to benchmarks on land. If the land sinks while the ocean surface stays at the same height in an Earth-centred frame, relative sea level rises at the gauge. Ocean changes can also differ along the coast, so two gauges can report different trends during the same years. [@r46NOAARelativeTrends] [@r46NOAAAltimetry]

## Two gauges over the same interval

Table 7 of NOAA Technical Report NOS CO-OPS 036 fits linear trends with autoregressive residuals to monthly mean sea levels over 1950–1999. Selecting the rows for The Battery and Sewells Point gives a comparison in the same units and over the same years. The vertical reference is the local land-tied station datum at each gauge. These are published historical fits, with uncertainty shown as standard errors. [@r46NOAAHistoricalGaugeFits]

| Station | NOAA ID | Monthly data interval | Vertical reference | Trend (mm/year) | Standard error (mm/year) |
| --- | --- | --- | --- | ---: | ---: |
| The Battery, New York | 8518750 | 1950–1999 | Local station datum, The Battery | 2.72 | 0.25 |
| Sewells Point, Virginia | 8638610 | 1950–1999 | Local station datum, Sewells Point | 4.48 | 0.30 |

The fitted rise was 1.76 mm/year faster at Sewells Point over this interval. The different zeros of the gauges do not by themselves explain the difference: adding a constant to every height at one station changes the intercept of its fitted line but leaves its slope unchanged. Movement of the land over time does affect that slope. [@r46NOAAHistoricalGaugeFits] [@r46NOAARelativeTrends]

## Comparing with a satellite measurement

Satellite altimetry measures sea surface height in a reference frame tied to the Earth rather than to a coastal benchmark. Geodetic measurements can help put a tide-gauge series into a comparable frame by estimating vertical land motion. The difference between the two published gauge slopes alone cannot tell us how much of it comes from land motion and how much comes from changes in the ocean. [@r46NOAAAltimetry] [@r46NOAARelativeTrends]

## See also

- [Sea level and climate](10-SEA-LEVEL-CLIMATE.md)
