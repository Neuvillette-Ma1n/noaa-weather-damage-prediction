# Predicting Property Damage from Severe Weather Events Using NOAA Data

**Course:** CS383

## Project Overview

This project investigates whether machine learning can predict recorded property damage caused by severe weather events using historical NOAA Storm Events data.

The project uses event type, state, month, day, and start time as input features to estimate property damage in dollars.

## Project Resources

- **Live Streamlit Application:** https://noaa-weather-damage-prediction-t4k6vpsycdhzm2mcsjsstf.streamlit.app/
- **GitHub Repository:** https://github.com/Neuvillette-Ma1n/noaa-weather-damage-prediction
- **NOAA Data Source:** https://www.ncei.noaa.gov/access/storm-events-database/
- **Jupyter Notebook:** See the `.ipynb` file in this repository.

## Dataset

The project uses NOAA Storm Events Details CSV files from 2000–2025.

- Original records: 1,594,017
- Records with recorded property damage after cleaning: 1,113,544
- Input features: EVENT_TYPE, STATE, MONTH_NAME, BEGIN_DAY, BEGIN_TIME

## Modeling

Several approaches were evaluated, including:
- Mean baseline
- Linear Regression
- Decision Tree
- Random Forest
- Log-Transformed Random Forest

The selected model was a Log-Transformed Random Forest.

## Final Test Results

| Model | MAE | R² |
|---|---:|---:|
| Mean Baseline | $944,057 | -0.000001 |
| Linear Regression | $1,168,424 | 0.0067 |
| Log-Transformed Random Forest | $509,036 | 0.00058 |

The selected model reduced MAE compared with the baseline, but its R² remained close to zero. This indicates substantial limitations in its ability to explain property damage variation.

## Limitations

The model uses a limited number of features and does not include event severity, detailed geographic information, or property exposure. Property damage values are highly skewed, and extreme losses are difficult to predict.

## Running the Application

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Disclaimer

This is an educational student project. Predictions are experimental estimates and must not be used for actual financial, insurance, emergency, or public-safety decisions.
