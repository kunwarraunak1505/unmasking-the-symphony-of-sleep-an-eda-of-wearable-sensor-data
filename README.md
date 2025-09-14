# Unmasking the Symphony of Sleep: An EDA of Wearable Sensor Data

## Overview

This project performs an Exploratory Data Analysis (EDA) on a novel dataset combining polysomnographic (PSG) and wearable sensor data. The goal is to identify hidden patterns and relationships within the data that can be leveraged to improve the accuracy of sleep stage classification algorithms.  This EDA aims to provide insights into the data's characteristics, potential biases, and valuable features for future machine learning model development.  The analysis includes visualizations and statistical summaries to understand the interplay between different sleep stages and the various sensor readings.

## How to Run

This project requires Python 3.  To run the analysis, follow these steps:

1. **Clone the repository:** `git clone <repository_url>`
2. **Install dependencies:** `pip install -r requirements.txt`
3. **Run the analysis:** `python main.py`

Ensure that you have the necessary dataset files in the appropriate directory as specified within the `main.py` script.  The dataset used in this project is currently not publicly available.


## Example Output

The analysis generates several visualizations, including:

* **Histograms and box plots:** Showing the distribution of various sensor readings for each sleep stage.
* **Correlation matrices:** Illustrating the relationships between different sensor readings.
* **Time series plots:** Visualizing the sensor data over time for individual sleep sessions.
* **Summary statistics:** Providing descriptive statistics for each sleep stage and sensor.

These outputs are saved as figures (e.g., PNG or JPG) and potentially as CSV files containing summary statistics in the `output` directory.  The specific outputs and their formats may vary depending on the analysis performed within `main.py`.  Detailed interpretations of the findings are included in a separate report (if applicable).


## Contributing

Contributions are welcome! Please open an issue or submit a pull request.


## License

[Specify your license here, e.g., MIT License]