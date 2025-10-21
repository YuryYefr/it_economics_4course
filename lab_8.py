# Клас для розрахунку ROI (Return On Investment)

class ROICalculator:
    def __init__(self, income, cost, investment):
        self.income = income          # Дохід
        self.cost = cost              # Собівартість
        self.investment = investment  # Інвестиції

    def calculate_roi(self):
        """ROI = (Дохід – Собівартість) / Інвестиції * 100%"""
        profit = self.income - self.cost
        roi = (profit / self.investment) * 100
        return roi

# 📊 Приклад: проект DroneVision AI
# Припустимо:
# інвестиції у розробку – 250 000 грн
# собівартість обслуговування – 60 000 грн
# дохід від продажів/ліцензій – 400 000 грн

drone_project = ROICalculator(income=400000, cost=60000, investment=250000)
roi_value = drone_project.calculate_roi()

print(f"Рентабельність інвестицій (ROI) для DroneVision AI: {roi_value:.2f}%")

# Інтерпретація
if roi_value > 100:
    print("✅ Проєкт є прибутковим і окупив інвестиції.")
elif roi_value == 100:
    print("⚖️ Проєкт вийшов на рівень беззбитковості.")
else:
    print("❌ Проєкт поки не окупив інвестиції.")
