# 🌍 Geospatial Sales Analysis

This project leverages **Location Intelligence** to analyze customer distribution and sales performance using interactive maps. By visualizing data on a real-world map, it identifies high-density sales zones (Hotspots) and high-value customers.

![Map Screenshot](map_screenshot.png)

## 📍 Features
* **Interactive Map:** Built with `Folium` allows panning and zooming over the target region.
* **Heatmap Layer:** Visualizes customer density to identify popular neighborhoods.
* **Smart Markers:** Automatically pins high-value transactions (Sales > $800) with distinct icons and popup details.

## 🛠 Tech Stack
* **Python**
* **Folium** (For map rendering)
* **Pandas** (For geospatial data handling)
* **NumPy** (For data simulation)

## 🚀 Usage
1. Install the required libraries:
pip install folium pandas

2. Run the script:
python map_analytics.py

3. Open `ahvaz_sales_map.html` in any web browser to explore the data.