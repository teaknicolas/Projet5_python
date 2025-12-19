import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np

def draw_plot():
    # 1. Import data
    df = pd.read_csv('epa-sea-level.csv')

    # 2. Create scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', s=10, label='Original Data')

    # 3. Create first line of best fit (All data)
    res_all = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    x_pred1 = pd.Series([i for i in range(1880, 2051)])
    y_pred1 = res_all.slope * x_pred1 + res_all.intercept
    plt.plot(x_pred1, y_pred1, 'r', label='Best Fit Line 1 (1880-2050)')

    # 4. Create second line of best fit (From year 2000)
    df_recent = df[df['Year'] >= 2000]
    res_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    x_pred2 = pd.Series([i for i in range(2000, 2051)])
    y_pred2 = res_recent.slope * x_pred2 + res_recent.intercept
    plt.plot(x_pred2, y_pred2, 'green', label='Best Fit Line 2 (2000-2050)')

    # 5. Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()
