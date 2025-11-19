import folium
from folium.plugins import HeatMap
import pandas as pd
import numpy as np

center_lat, center_lon = 31.3200, 48.6600

num_customers = 100
lats = center_lat + np.random.normal(0, 0.02, num_customers)
lons = center_lon + np.random.normal(0, 0.02, num_customers)
sales = np.random.randint(100, 1000, num_customers)

df = pd.DataFrame({
    'Lat': lats,
    'Lon': lons,
    'Sales': sales
})

m = folium.Map(location=[center_lat, center_lon], zoom_start=13)

for index, row in df.iterrows():
    if row['Sales'] > 800:
        folium.Marker(
            location=[row['Lat'], row['Lon']],
            popup=f"High Value Customer: ${row['Sales']}",
            icon=folium.Icon(color='red', icon='star')
        ).add_to(m)

heat_data = df[['Lat', 'Lon']].values.tolist()

HeatMap(heat_data, radius=15).add_to(m)

m.save('ahvaz_sales_map.html')