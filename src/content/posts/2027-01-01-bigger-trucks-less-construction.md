---
title: "Since 1975, pick-up trucks have grown 34% in weight while US construction productivity has declined 36%"
description: "Average new U.S. pickup weight (EPA) vs. construction real value added per worker (BEA), 1975–2025."
tags: ["economics"]
image: "/assets/trucks-construction/trucks_vs_construction.svg"
---

In 2023, Austan Goolsbee and Chad Syverson published [a paper on U.S. construction productivity](https://bfi.uchicago.edu/insight/research-summary/the-strange-and-awful-path-of-productivity-in-the-us-construction-sector/) with a great title: *The Strange and Awful Path of Productivity in the U.S. Construction Sector*. While labor productivity for the rest of the U.S. economy roughly doubled over the last fifty years, construction went backward. A construction worker today produces less real value added than one did in 1970.

Over the exact same stretch, the pickup trucks parked outside every job site—and every suburban Costco—got noticeably larger. I wanted to see both curves on the same chart.

![Percent change since 1975: average new U.S. pickup truck weight rose 34% (4,015 to 5,366 lbs), all new vehicles rose 9% (4,060 to 4,441 lbs, +39% since 1981), and U.S. construction productivity fell 36% ($167k to $106k real value added per FTE worker in 2017 dollars).](/assets/trucks-construction/trucks_vs_construction.svg)

From 1975 to 2025, the average new pickup truck went from 4,015 lbs to 5,366 lbs (+34%, peaking at 5,485 lbs in 2014, and up 52% from its 1987 low). Average weight across all new light-duty vehicles dipped during the post-oil-crisis downsizing to 3,200 lbs in 1981, then climbed 39% to 4,441 lbs. Meanwhile, real value added per full-time-equivalent construction worker fell 36%, from $167k to $106k in 2017 dollars.

<!--more-->

Obviously bigger trucks aren't *causing* the collapse in construction productivity, though if you want a fun spurious correlation it's `r = −0.80` over the full 50 years (and `r = −0.88` since 1987). Goolsbee and Syverson point to more plausible culprits: deteriorating efficiency turning materials into finished buildings, plus zoning and permitting frictions that keep productive regions from growing their share of national construction.

Still, it's a funny pair of lines. In 1975, the average new sedan actually outweighed the average new pickup by 46 pounds. By 2024, the average pickup outweighed the average sedan by about 1,700 pounds—and light trucks and SUVs had gone from 19% of new U.S. vehicles to 66%.

## Data

The cleaned 1975–2025 table and SVG plotting script are here: [data.csv](/assets/trucks-construction/data.csv) and [plot.py](/assets/trucks-construction/plot.py).

- **Vehicle weights (1975–2025):** [EPA Automotive Trends Report](https://www.epa.gov/automotive-trends) (February 2026 release, [PDF](https://www.epa.gov/system/files/documents/2026-02/420r26001.pdf), Table 3.1 and Figure 3.6; interactive portal at [Explore the Automotive Trends Data](https://www.epa.gov/automotive-trends/explore-automotive-trends-data)). EPA reports inertia weight, which is curb weight plus 300 lbs. Model year 2025 values are preliminary (shown with open circles).
- **Construction productivity (1975–2025):** Following Goolsbee and Syverson's [BFI working paper](https://bfi.uchicago.edu/working-paper/the-strange-and-awful-path-of-productivity-in-the-u-s-construction-sector/), labor productivity is real value added divided by full-time-equivalent (FTE) employees, using [BEA GDP by Industry](https://www.bea.gov/data/gdp/gdp-industry) ([1947–1997 historical NAICS value added](https://apps.bea.gov/industry/xls/GDPbyInd_VA_NAICS_1947-1997.xls) spliced at 1997 onto the December 2026 [ValueAdded.xlsx](https://apps.bea.gov/industry/Release/XLS/GDPxInd/ValueAdded.xlsx) chain-type quantity index) and BEA FTE employment ([1948–1997 SIC employment](https://apps.bea.gov/industry/xls/GDPbyInd_VA_SIC.xls) and NIPA Table 6.5D from [NipaDataA.txt](https://apps.bea.gov/national/Release/TXT/NipaDataA.txt)).
