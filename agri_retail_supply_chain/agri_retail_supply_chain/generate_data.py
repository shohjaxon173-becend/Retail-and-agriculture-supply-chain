import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)
n_rows = 5000

products = {
    'Tomatoes': {'shelf_life': 10, 'base_price': 2.5},
    'Apples': {'shelf_life': 30, 'base_price': 1.8},
    'Strawberries': {'shelf_life': 5, 'base_price': 5.0},
    'Potatoes': {'shelf_life': 60, 'base_price': 0.9},
    'Spinach': {'shelf_life': 7, 'base_price': 3.2}
}

farms = ['Farm_North', 'Farm_South', 'Farm_Valley', 'AgroCorp_East']
warehouses = ['Hub_Central', 'Hub_West', 'Hub_Metro']
stores = [f'Retail_Store_{i}' for i in range(1, 16)]

data = []
start_date = datetime(2025, 1, 1)

for i in range(n_rows):
    prod = random.choice(list(products.keys()))
    farm = random.choice(farms)
    hub = random.choice(warehouses)
    store = random.choice(stores)
    
    harvest_date = start_date + timedelta(days=random.randint(0, 360))
    transit_days = np.random.randint(1, 6)
    storage_days = np.random.randint(1, 8)
    total_lead_time = transit_days + storage_days
    avg_temp = round(np.random.normal(5.0, 2.5), 1)
    
    shelf_life = products[prod]['shelf_life']
    time_ratio = total_lead_time / shelf_life
    temp_penalty = max(0, (avg_temp - 6.0) * 0.04)
    spoilage_rate = min(0.85, max(0.01, round(time_ratio * 0.4 + temp_penalty + np.random.normal(0, 0.03), 3)))
    
    shipped_qty_kg = np.random.randint(200, 2000)
    spoiled_qty_kg = round(shipped_qty_kg * spoilage_rate, 1)
    sold_qty_kg = round(shipped_qty_kg - spoiled_qty_kg, 1)
    
    price = products[prod]['base_price']
    revenue = round(sold_qty_kg * price, 2)
    loss_cost = round(spoiled_qty_kg * (price * 0.6), 2)
    
    data.append([
        f'SHP_{10000+i}', harvest_date.strftime('%Y-%m-%d'), prod, farm, hub, store,
        transit_days, storage_days, total_lead_time, avg_temp,
        shipped_qty_kg, spoiled_qty_kg, sold_qty_kg, spoilage_rate, revenue, loss_cost
    ])

columns = [
    'shipment_id', 'harvest_date', 'product', 'farm_source', 'distribution_hub', 'retail_store',
    'transit_days', 'warehouse_days', 'total_lead_time', 'avg_transit_temp_c',
    'shipped_kg', 'spoiled_kg', 'sold_kg', 'spoilage_rate', 'revenue_usd', 'loss_usd'
]

df = pd.DataFrame(data, columns=columns)
df.to_csv('agri_retail_supply_chain.csv', index=False)
print("Датасет agri_retail_supply_chain.csv успешно создан!")
