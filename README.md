# Dataset Analytica 🤖📊

Dataset Analytica is an interactive Python application designed to streamline the process of finding, cleaning, and visualizing data. It features both a **Command-Line Orchestrator** and a fully-fledged **Streamlit Web Dashboard**.

## Features

- 🔎 **Smart Search (Kaggle Integration)**: Search and download datasets directly from Kaggle without leaving the app.
- 🧹 **Auto-Clean Data**: Automatically handles missing values by imputing means for numeric columns and most-frequent categories for text columns.
- 🎨 **Dynamic Visualizations**: Generate beautiful Histograms, Scatter Plots, and Correlation Heatmaps using Seaborn.
- 💻 **Terminal Dashboard**: A centralized CLI orchestrator (`main.py`) to run tasks quickly.
- 🌐 **Web UI**: A clean, tabbed Streamlit interface for a comprehensive visual data experience.

## Getting Started

### Prerequisites
Make sure you have Python installed, and then install the required dependencies:
```bash
pip install -r requirements.txt
```
*(Requires: streamlit, pandas, numpy, matplotlib, seaborn, scikit-learn, kaggle)*

**Note on Kaggle API**: To use the Kaggle download features, ensure you have your `kaggle.json` API token placed in the appropriate `.kaggle` folder in your user directory (e.g., `C:\Users\YourUser\.kaggle\kaggle.json`).

### Running the App

To start the central Terminal Dashboard Orchestrator, simply run:
```bash
python main.py
```

From the terminal menu, you can press **`1`** to instantly launch the Streamlit Web UI, or use the terminal interface to clean and visualize local CSV files!

## Project Structure
- `main.py` - The central Terminal Dashboard orchestrator.
- `dashboard.py` - The Streamlit Web UI application.
- `data_manager.py` - Handles Kaggle API integration and automated data cleaning logic.
- `visualization.py` - Contains all Matplotlib and Seaborn plotting functions.
- `requirements.txt` - Project dependencies.
