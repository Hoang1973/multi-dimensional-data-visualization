"""
Script to generate multi-dimensional data visualizations for the
CMP_SC-8630 data visualization assignment. The script loads three
real-world datasets related to climate and hydrology and produces
visualizations that explore patterns across multiple variables and
dimensions. The resulting figures are saved to the ``output``
directory. The datasets used here include:

* ``weather_data.csv`` – daily weather observations for multiple
  cities in New Zealand (2016–2017) containing temperature,
  humidity, wind, pressure and precipitation variables. Source:
  mosaicData package within the Rdatasets collection.
* ``global_temp.csv`` – NASA Goddard Institute for Space Studies
  (GISTEMP) global land–ocean temperature anomalies from 1880 to
  2025. Monthly anomalies relative to the 1951–1980 baseline are
  provided. Source: NASA GISS via data.giss.nasa.gov.
* ``minnesota_weather.csv`` – monthly weather summary for six
  Minnesota agricultural sites (1927–1936) including cooling and
  heating degree days, precipitation and temperature extremes.
  Source: agridat package within Rdatasets.

The visualizations include heatmaps, scatter plots and line charts
to illustrate how variables such as temperature, humidity and
precipitation vary over time and across different locations.
"""

import os
from typing import List

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from matplotlib.lines import Line2D


def ensure_output_dir(path: str) -> None:
    """Ensure that the output directory exists."""
    os.makedirs(path, exist_ok=True)


def plot_weather_heatmap(df: pd.DataFrame, outdir: str) -> str:
    """Create a heatmap of average temperature by city and month."""
    # 1. Compute the average monthly temperature for each city
    df_grouped = df.groupby(['city', 'month'])['avg_temp'].mean().reset_index()
    
    # 2. Pivot the result to create a matrix
    pivot_df = df_grouped.pivot(index='city', columns='month', values='avg_temp')
    
    # 3. Ensure the columns (months) are sorted in calendar order
    pivot_df = pivot_df.sort_index(axis=1)
    
    # 4. Create a heatmap using seaborn
    plt.figure(figsize=(10, 4))
    sns.heatmap(
        pivot_df, 
        cmap='coolwarm', 
        annot=True, 
        fmt='.1f', 
        cbar_kws={'label': 'Average temperature'}
    )
    
    # 5. Set labels and titles
    plt.title("Average monthly temperature by city")
    plt.xlabel("Month")
    plt.ylabel("City")
    
    # 6. Save the figure
    plt.tight_layout()
    out_path = os.path.join(outdir, "weather_heatmap.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    
    return out_path


def plot_weather_scatter(df: pd.DataFrame, outdir: str) -> str:
    """Create a scatter plot exploring relationships between humidity,
    temperature and precipitation."""
    
    # Copy DataFrame to avoid SettingWithCopyWarning
    df = df.copy()
    
    # 1. Clean the 'precip' column
    df['precip'] = pd.to_numeric(df['precip'], errors='coerce').fillna(0.0)
    
    # 2. Set up the figure
    plt.figure(figsize=(9, 6))
    
    # 3. Set a marker size range
    size_range = (20, 300)
    
    # Define a color palette mapped to cities for consistency in custom legend
    cities = df['city'].dropna().unique()
    palette = sns.color_palette("tab10", n_colors=len(cities))
    city_colors = dict(zip(cities, palette))
    
    # 4. Generate a scatter plot
    ax = sns.scatterplot(
        data=df, 
        x='avg_humidity', 
        y='avg_temp', 
        hue='city', 
        palette=city_colors,
        size='precip', 
        sizes=size_range, 
        alpha=0.65, 
        legend=False
    )
    
    # 5. Create a custom legend for the cities (hue)
    city_handles = [Line2D([0], [0], marker='o', color='w', 
                           markerfacecolor=city_colors[city], markersize=8) 
                    for city in cities]
    leg_city = ax.legend(city_handles, cities, title="City", 
                         loc="upper left", bbox_to_anchor=(1.02, 1.0))
    ax.add_artist(leg_city)
    
    # 6. Create a custom legend for precipitation sizes (size)
    min_p, max_p = df['precip'].min(), df['precip'].max()
    precip_vals = [0.0, max_p * 0.33, max_p * 0.66, max_p]
    precip_labels = [f"{v:.2f}" for v in precip_vals]
    mapped_sizes = np.interp(precip_vals, (min_p, max_p), size_range)
    
    precip_handles = [plt.scatter([], [], s=s, color='gray', alpha=0.65) for s in mapped_sizes]
    ax.legend(precip_handles, precip_labels, title="Precipitation", 
              loc="lower left", bbox_to_anchor=(1.02, 0.0))
    
    # 7. Add labels and title
    plt.xlabel("Average relative humidity (%)")
    plt.ylabel("Average temperature (°F)")
    plt.title("Daily weather: temperature vs humidity with precipitation (size)")
    
    # 8. Save the figure
    plt.tight_layout()
    out_path = os.path.join(outdir, "weather_scatter.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    
    return out_path


def plot_global_temp_heatmap(df: pd.DataFrame, outdir: str) -> str:
    """Create a heatmap of global temperature anomalies by year and month."""
    
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    # 1. Reshape the dataframe from wide to long format
    df_long = pd.melt(df, id_vars=['Year'], value_vars=months, 
                      var_name='Month', value_name='Anomaly')
    
    # 2. Map Month abbreviations to month numbers
    month_map = {m: i + 1 for i, m in enumerate(months)}
    df_long['MonthNum'] = df_long['Month'].map(month_map)
    
    # 3. Pivot the long dataframe back to a matrix
    pivot_df = df_long.pivot(index='Year', columns='MonthNum', values='Anomaly')
    
    # 4. Ensure the matrix is sorted by year index in ascending order
    pivot_df = pivot_df.sort_index(ascending=True)
    
    # 5. Set up the figure
    plt.figure(figsize=(10, 8))
    
    # 6. Draw a heatmap
    ax = sns.heatmap(
        pivot_df, 
        cmap='coolwarm', 
        vmin=-1.5, 
        vmax=1.5, 
        cbar_kws={'label': "Temperature anomaly (°C relative to 1951–1980)"},
        linewidths=0, 
        linecolor="white"
    )
    
    # 7. Customize x-ticks
    ax.set_xticks(np.arange(12) + 0.5)
    ax.set_xticklabels(months, rotation=45)
    
    # 8. Add labels and title
    plt.title("Global land–ocean temperature anomalies (1880–2025)")
    plt.xlabel("Month")
    plt.ylabel("Year")
    
    # 9. Save the figure
    plt.tight_layout()
    out_path = os.path.join(outdir, "global_temp_heatmap.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    
    return out_path


def plot_minnesota_precip_line(df: pd.DataFrame, outdir: str) -> str:
    """Create a line chart of monthly precipitation by site over time."""
    
    df = df.copy()
    
    # 1. Create a datetime column
    # Ensure year and mo are strings to create standard YYYY-MM-DD format
    df['date'] = pd.to_datetime(df['year'].astype(str) + '-' + df['mo'].astype(str) + '-01')
    
    # 2. Set up the figure
    plt.figure(figsize=(10, 6))
    
    # 3. Create a line plot
    sns.lineplot(data=df, x='date', y='precip', hue='site')
    
    # 4. Set labels and title
    plt.title("Monthly precipitation by Minnesota site (1927–1936)")
    plt.xlabel("Year")
    plt.ylabel("Precipitation (inches)")
    
    # 5. Place the legend outside the plot box
    plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left", title="Site")
    
    # 6. Save the figure
    plt.tight_layout()
    out_path = os.path.join(outdir, "minnesota_precip_line.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    
    return out_path


def main() -> List[str]:
    """Run all visualizations and return a list of generated file paths."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, "data")
    out_dir = os.path.join(base_dir, "output_student")
    ensure_output_dir(out_dir)
    figures: List[str] = []

    # Load and plot weather data
    weather_path = os.path.join(data_dir, "weather_data.csv")
    weather_df = pd.read_csv(weather_path)
    # Plot heatmap and scatter
    figures.append(plot_weather_heatmap(weather_df, out_dir))
    figures.append(plot_weather_scatter(weather_df, out_dir))

    # Load and plot global temperature anomalies
    global_path = os.path.join(data_dir, "global_temp.csv")
    global_df = pd.read_csv(global_path, skiprows=1)
    # Replace *** with NA and convert to numeric
    global_df = global_df.replace("***", pd.NA)
    for col in global_df.columns[1:]:
        global_df[col] = pd.to_numeric(global_df[col], errors="coerce")
    figures.append(plot_global_temp_heatmap(global_df, out_dir))

    # Load and plot Minnesota weather data
    minn_path = os.path.join(data_dir, "minnesota_weather.csv")
    minn_df = pd.read_csv(minn_path)
    figures.append(plot_minnesota_precip_line(minn_df, out_dir))
    
    return figures


if __name__ == "__main__":
    generated = main()
    print("Generated figures:")
    for path in generated:
        print(path)