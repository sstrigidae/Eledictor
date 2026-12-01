# Eledictor

Can a country's socio-economic and demographic profile tell you which side of the political spectrum its government leans to? Eledictor builds a country-year dataset from 1965 to 2023 and trains regression models to predict a government's left/right score.

## Target

The target comes from the [Comparative Political Data Set (CPDS)](https://cpds-data.org/): the cabinet share of left and right parties, combined into a single score in [-1, 1].

```
political_score = gov_right / 100 - gov_left / 100
```

CPDS mostly covers OECD and EU countries, so out of 12,892 country-year rows, 1,807 carry a label.

## Pipeline

1. **Collection**: World Bank (GDP per capita, Gini, unemployment, literacy), Our World in Data (Gini), IMF (government debt), and UN population by age, scraped from the UN Data Portal API (`scripts/scraper.py`).
2. **Merging and imputation**: join on ISO code and year, per-country linear interpolation, forward fill, regional means.
3. **Feature engineering**: age-structure rates, youth bulge, population aging, mean age, growth rate, 5-year percentage changes, previous year's score.
4. **Exploration**: correlation analysis, IQR outlier audit, log transforms, regional trends, PCA (8 components keep 77.4% of the variance), DBSCAN and HDBSCAN clustering with t-SNE.
5. **Modelling**: Ridge, decision tree and XGBoost, tuned with `GridSearchCV`. Years up to 2022 are used for training and testing, later years are held out.

## Results

| Model | Hold-out MSE | Hold-out MAE |
|---|---|---|
| Ridge | 0.415 | 0.495 |
| Decision tree | 0.403 | 0.432 |
| **XGBoost** | **0.299** | **0.403** |

<p align="center">
  <img src="results/top20_ridge_features_with_last_year_score.png" width="600" alt="Top 20 Ridge coefficients">
</p>

Limitations: the hold-out set only covers the most recent years, and the train/test split inside the training period is random rather than temporal. A rolling time-based split is the natural next step.

## Repository layout

```
data/
  raw/                  source datasets (CPDS, World Bank, IMF, ...)
  *.pkl                 intermediate datasets
notebooks/
  data.ipynb            collection, merging, imputation, features, EDA, PCA, clustering
  modelling.ipynb       Ridge, decision tree, XGBoost
scripts/
  scraper.py            UN Data Portal scraper
  process_countries_data.py
results/                figures
```

## Running it

```bash
pip install pandas numpy scikit-learn xgboost hdbscan matplotlib seaborn requests jupyter
export UNDATA_TOKEN=...   # only needed to re-run the UN scraping cell
jupyter notebook notebooks/data.ipynb
```

Run `data.ipynb` first, then `modelling.ipynb`.

## Authors

[Denys Shcherba](https://github.com/sstrigidae) (data collection, feature engineering, PCA and clustering, modelling) and Irina Kozak (imputation, Gini data, final EDA).
