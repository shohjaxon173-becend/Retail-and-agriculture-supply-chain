import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
df = pd.read_csv('agri_retail_supply_chain.csv')

total_shipped = df['shipped_kg'].sum()
total_spoiled = df['spoiled_kg'].sum()
overall_spoilage = (total_spoiled / total_shipped) * 100
total_loss = df['loss_usd'].sum()

print("--- KEY SUPPLY CHAIN METRICS ---")
print(f"Общий объем поставок: {total_shipped:,.0f} кг")
print(f"Общий объем списаний: {total_spoiled:,.0f} кг ({overall_spoilage:.2f}%)")
print(f"Финансовые потери из-за порчи: ${total_loss:,.2f}\n")

prod_summary = df.groupby('product')[['shipped_kg', 'spoiled_kg', 'loss_usd']].sum()
prod_summary['spoilage_pct'] = (prod_summary['spoiled_kg'] / prod_summary['shipped_kg']) * 100
print("--- ПОТЕРИ ПО ПРОДУКТАМ ---")
print(prod_summary.sort_values(by='loss_usd', ascending=False), "\n")

plt.figure(figsize=(10, 6))
sns.scatterplot(data=df.sample(1000), x='avg_transit_temp_c', y='spoilage_rate', hue='product', alpha=0.7)
plt.axvline(6.0, color='red', linestyle='--', label='Макс. допустимая температура (6°C)')
plt.title('Зависимость уровня порчи от температуры транспортировки')
plt.xlabel('Средняя температура в пути (°C)')
plt.ylabel('Доля испорченного товара (Spoilage Rate)')
plt.legend()
plt.tight_layout()
plt.savefig('1_temp_vs_spoilage.png', dpi=300)
plt.close()

plt.figure(figsize=(8, 5))
hub_perf = df.groupby('distribution_hub')['loss_usd'].sum().reset_index()
sns.barplot(data=hub_perf, x='distribution_hub', y='loss_usd', hue='distribution_hub', palette='Reds_d', legend=False)
plt.title('Финансовые потери по распределительным центрам (USD)')
plt.xlabel('Распределительный хаб')
plt.ylabel('Убытки от списаний ($)')
plt.tight_layout()
plt.savefig('2_hub_losses.png', dpi=300)
plt.close()

plt.figure(figsize=(9, 5))
sns.boxplot(data=df, x='farm_source', y='total_lead_time', hue='farm_source', palette='Set2', legend=False)
plt.title('Распределение общего времени доставки (Lead Time) по фермам')
plt.xlabel('Поставщик (Ферма)')
plt.ylabel('Дней от сбора до магазина')
plt.tight_layout()
plt.savefig('3_farm_lead_time.png', dpi=300)
plt.close()

print("Графики успешно сохранены в папку проекта!")
