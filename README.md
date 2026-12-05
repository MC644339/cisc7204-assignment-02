# Historical automobile sales

Chen Yu · CISC7204 Assignment 02, Module 05

I visualized the automobile sales series from the IBM Skills Network course exercise. I grouped the 2,112 course records from 1980–2023 by year to inspect the historical pattern, then used the dataset’s recession indicator and vehicle categories to compare typical sales across periods.

- The mean sales measure is **1,381.74** over recession observations and **3,679.95** over non-recession observations in the coursework file.
- The annual line chart shows how averages move over time. The grouped bar chart shows whether that pattern is shared across vehicle types.
- The comparisons summarize the teaching dataset. They cannot isolate the effect of a recession from other changes over the period.

![Average automobile sales by year](figures/annual-sales.png)

![Average sales by vehicle type during recession and non-recession periods](figures/sales-by-vehicle-type.png)

The images are outputs from my completed coursework. The condensed script reproduces the group summaries and two charts from your authorized copy of the IBM Skills Network exercise CSV. Use Python 3.11+.

```bash
python -m pip install -r requirements.txt
python analysis.py /path/to/automobile-sales.csv
```
