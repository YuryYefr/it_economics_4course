import numpy as np
import matplotlib.pyplot as plt

# Роки прогнозу
years = np.arange(2024, 2031)
# Поточний попит (млн доларів)
current_demand = 2000
# Середній річний темп зростання (15%)
growth_rate = 0.15

# Розрахунок прогнозу
demand_forecast = current_demand * (1 + growth_rate) ** (years - 2024)

# Візуалізація
plt.plot(years, demand_forecast, marker='o')
plt.title('Прогноз попиту на ПЗ для безпілотників (2024–2030)')
plt.xlabel('Рік')
plt.ylabel('Обсяг ринку, млн доларів')
plt.grid(True)
plt.show()

# Вивід таблиці
for y, d in zip(years, demand_forecast):
    print(f"{y}: {d:.0f} млн $")
