import pandas as pd
import numpy_financial as npf

# --- Вихідні дані проекту Drone AI ---
initial_investment = 130000  # початкові інвестиції
monthly_cash_flows = [25000, 25000, 25000, 25000, 25000, 25000, 25000]  # грошовий потік за місяці
discount_rate = 0.1  # ставка дисконту річна (10%)

# --- Перетворимо щомісячні потоки у річні (для прикладу) ---
# Якщо хочемо залишити місячні, просто дисконтуємо по місяцях, i/12
n_months = len(monthly_cash_flows)

# --- Розрахунок накопичуваного грошового потоку ---
cumulative_cash_flow = []
cum_sum = 0
for cf in monthly_cash_flows:
    cum_sum += cf
    cumulative_cash_flow.append(cum_sum)

# --- Дисконтований грошовий потік ---
discounted_cash_flow = [cf / (1 + discount_rate/12)**(i+1) for i, cf in enumerate(monthly_cash_flows)]

# --- Наростаючий дисконтований грошовий потік ---
cumulative_discounted_cash = []
cum_disc = 0
for cf in discounted_cash_flow:
    cum_disc += cf
    cumulative_discounted_cash.append(cum_disc)

# --- Фінансові показники ---
npv = npf.npv(discount_rate/12, monthly_cash_flows) - initial_investment
irr = npf.irr([-initial_investment] + monthly_cash_flows)
pi = (npv + initial_investment) / initial_investment

# Дисконтований період окупності
dpp = 0
for i, cum_cf in enumerate(cumulative_discounted_cash):
    if cum_cf >= initial_investment:
        # Інтерполяція для більш точного моменту окупності
        prev_cum = cumulative_discounted_cash[i-1] if i > 0 else 0
        dpp = i + (initial_investment - prev_cum) / discounted_cash_flow[i]
        break

# --- Створення таблиці в DataFrame ---
df = pd.DataFrame({
    "Місяць": range(1, n_months+1),
    "Грошовий потік (CF)": monthly_cash_flows,
    "Накопичений CF": cumulative_cash_flow,
    "Дисконтований CF": discounted_cash_flow,
    "Накопичений дисконтований CF": cumulative_discounted_cash
})

# --- Додатковий лист з показниками проекту ---
indicators = pd.DataFrame({
    "Показник": ["NPV", "IRR", "PI", "DPP (міс.)"],
    "Значення": [npv, irr, pi, dpp]
})

# --- Запис в Excel ---
with pd.ExcelWriter("DroneAI_Investment_Analysis.xlsx") as writer:
    df.to_excel(writer, sheet_name="Грошові потоки", index=False)
    indicators.to_excel(writer, sheet_name="Показники проекту", index=False)

print("Файл DroneAI_investment_analysis.xlsx створено успішно!")
