# Predictive Analytics Using Historical Data

## Overview

This project demonstrates predictive analytics using historical sales data. A Linear Regression model is built to analyze past sales trends and forecast future sales values. The project includes data preprocessing, model training, performance evaluation, and visualization of actual and predicted results.

## Features

- Data loading and preprocessing
- Historical trend analysis
- Linear Regression model implementation
- Future sales forecasting
- Model evaluation using MAE, RMSE, and R² Score
- Data visualization with Matplotlib

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-Learn

## Project Structure

```
Predictive-Analytics-Project/
│
├── sales_data.csv
├── predictive_analytics.py
├── forecast_graph.png
├── README.md
└── .gitignore
```

## Dataset

The dataset contains historical monthly sales records.

| Month | Sales |
|---------|---------|
| 1 | 1200 |
| 2 | 1350 |
| 3 | 1280 |
| 4 | 1420 |
| 5 | 1510 |
| 6 | 1650 |
| 7 | 1720 |
| 8 | 1800 |
| 9 | 1950 |
| 10 | 2100 |
| 11 | 2250 |
| 12 | 2400 |

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Predictive-Analytics-Project.git
cd Predictive-Analytics-Project
```

Install required libraries:

```bash
pip install pandas numpy matplotlib scikit-learn
```

## Usage

Run the project:

```bash
python predictive_analytics.py
```

The program will:

1. Load the historical sales dataset
2. Train a Linear Regression model
3. Evaluate model performance
4. Predict future sales values
5. Display a forecast graph

## Model Evaluation Metrics

The following metrics are used to evaluate model performance:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

## Sample Output

```text
Model Performance

MAE: 65.32
RMSE: 78.21
R² Score: 0.97

Future Predictions

Month 13: 2430.54
Month 14: 2541.62
Month 15: 2652.70
Month 16: 2763.78
Month 17: 2874.86
Month 18: 2985.94
```

## Visualization

The project generates a graph showing:

- Historical Sales Data
- Regression Trend Line
- Future Forecasted Sales

## Learning Outcomes

- Understanding predictive analytics
- Building regression models
- Forecasting future trends
- Evaluating machine learning models
- Data visualization techniques

## Future Enhancements

- Support for larger datasets
- Time-series forecasting using ARIMA or Prophet
- Interactive dashboard using Streamlit
- Multiple regression features
- Real-time forecasting system

## Author

Navadeep Dhanavath

## License

This project is licensed under the MIT License.
