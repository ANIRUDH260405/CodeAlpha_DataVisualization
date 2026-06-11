# Superstore Sales Data Visualization Project

A data visualization portfolio project built with Python in VS Code.

## What this project does
- Loads and explores a retail sales dataset (500 orders)
- Cleans and analyzes data using pandas
- Creates 6 different chart types using Matplotlib and Seaborn
- Combines all charts into a single professional dashboard
- Generates a written data story with key insights

## Charts built
| Chart | Type | Insight |
|---|---|---|
| chart1_bar.png | Bar chart | Sales comparison by category |
| chart2_line.png | Line chart | Monthly sales trend over time |
| chart3_pie.png | Pie chart | Sales share by region |
| chart4_scatter.png | Scatter plot | Sales vs profit relationship |
| chart5_heatmap.png | Heatmap | Profit by category and region |
| chart6_boxplot.png | Box plot | Sales distribution by segment |
| dashboard.png | Dashboard | All 6 charts in one layout |

## Tools used
- Python 3.14
- pandas 3.0.3
- matplotlib 3.10.9
- seaborn 0.13.2
- numpy 2.4.2

## How to run
1. Clone the repository
2. Install libraries: `pip install pandas matplotlib seaborn numpy`
3. Run scripts in this order:
   - `python explore.py`
   - `python charts.py`
   - `python advanced_charts.py`
   - `python dashboard.py`
   - `python summary.py`

## Key insights from the data
- West region leads in total sales at 28.3%
- Technology in East has the lowest average profit
- Some orders show negative profit across all categories
- Office Supplies leads in total sales volume