## Forecast Visualization

![Forecast](forecast.png)
# Natural Gas Price Forecasting

## Overview

This project estimates natural gas purchase prices for any date between **31 October 2020** and **30 September 2025**.

Historical prices are estimated using **linear interpolation**, while future prices are forecast using **Holt-Winters Exponential Smoothing**.

---

## Features

- Estimate natural gas prices for any historical date
- Forecast prices up to one year beyond the dataset
- Automatic date validation
- Time-series visualization
- Modular and reusable code structure

---

## Technologies Used

- Python
- Pandas
- SciPy
- Matplotlib
- Statsmodels

---


## Methodology

### 1. Data Processing

- Loaded the monthly natural gas price dataset using Pandas.
- Converted dates into datetime objects.

### 2. Historical Price Estimation

Historical prices are estimated using **linear interpolation** between monthly observations.

### 3. Forecasting

Future prices are predicted using the **Holt-Winters Exponential Smoothing** model with:

- Additive trend
- Additive seasonality
- 12-month seasonal period

### 4. Final Estimation

The forecasted prices are combined with the historical dataset, and a single interpolation model is built to estimate prices for any supported date.

---

## Example

Input
2024-10-15


Output


11.946

### Running the Project
python task1final.py