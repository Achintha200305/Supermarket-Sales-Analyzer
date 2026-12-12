# 📊 Supermarket Sales Distribution & Anomaly Detection Dashboard

An interactive data analytics web application built with **Python** and **Streamlit** using **Object-Oriented Programming (OOP)** principles.

## 🏗️ System Architecture
- **`Analyzer.py` (`DataManager`)**: Handles data ingestion, cleaning, deduplication, schema standardization, and multi-dimensional filtering (by Branch & Product Line).
- **`DistributionAnalyzer.py`**: Computes core statistical metrics (Mean, Median, StdDev, Skewness) and implements the **Interquartile Range (IQR)** method for automated outlier detection.
- **`ChartGenerator.py`**: Dynamically renders combined Box Plots and Histograms using Matplotlib.
- **`app.py`**: Interactive Streamlit dashboard UI with real-time KPI cards and anomaly tables.

## 🛠️ Tech Stack
- Python | Pandas | Matplotlib | Streamlit | OOP

## 🚀 How to Run Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
