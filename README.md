# Sea Level Predictor

A Python data analysis and plotting script using `pandas`, `matplotlib`, and `scipy` on historical sea level data (`epa-sea-level.csv`) to project sea level rise through `2050`.

## What It Does

Inside `draw_plot()` in `sea_level_predictor.py`, the script:
* Plots `CSIRO Adjusted Sea Level` against `Year` as a scatter plot
* Fits a linear regression line across the full dataset through `2050` using `scipy.stats.linregress`
* Fits a second linear regression line from `2000` through the latest year in the dataset and extends it to `2050`
* Labels the axes `Year` and `Sea Level (inches)`, sets the title `Rise in Sea Level`, and saves `sea_level_plot.png`

## Files

* `sea_level_predictor.py` — Scatter plot and linear regression logic (`draw_plot`)
* `main.py` — Executes `draw_plot()` and runs `test_module.py`
* `test_module.py` — Unit tests for labels, title, and regression lines
* `epa-sea-level.csv` — Sea level dataset
* `sea_level_plot.png` — Generated output chart

## Run Locally

Open a terminal in the project folder and run:

```bash
python main.py
```
