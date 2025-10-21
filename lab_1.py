import pandas as pd
import numpy as np

# -----------------------------------------------------------
# 1. Визначення структури моделі функціональних точок
# -----------------------------------------------------------

# Категорії функцій
CATEGORIES = ["ILF", "EIF", "EI", "EO", "EQ"]

# Коефіцієнти складності (табл. 7 згідно IFPUG)
WEIGHTS = {
    "ILF": {"Low": 7, "Average": 10, "High": 15},
    "EIF": {"Low": 5, "Average": 7, "High": 10},
    "EI": {"Low": 3, "Average": 4, "High": 6},
    "EO": {"Low": 4, "Average": 5, "High": 7},
    "EQ": {"Low": 3, "Average": 4, "High": 6}
}

# -----------------------------------------------------------
# 2. Вихідні дані (опис ILF, EIF, EI, EO, EQ)
# -----------------------------------------------------------

# Для прикладу беремо модель інтернет-магазину
functions = [
    # ILF (Internal Logical Files)
    {"Type": "ILF", "Name": "Users", "DET": 8, "RET": 1},
    {"Type": "ILF", "Name": "Orders", "DET": 12, "RET": 2},
    {"Type": "ILF", "Name": "Products", "DET": 15, "RET": 2},

    # EIF (External Interface Files)
    {"Type": "EIF", "Name": "PaymentsAPI", "DET": 10, "RET": 1},
    {"Type": "EIF", "Name": "DeliveryService", "DET": 8, "RET": 1},

    # EI (External Inputs)
    {"Type": "EI", "Name": "LoginRequest", "DET": 5, "FTR": 2},
    {"Type": "EI", "Name": "OrderCreation", "DET": 8, "FTR": 3},
    {"Type": "EI", "Name": "AddProduct", "DET": 7, "FTR": 2},

    # EO (External Outputs)
    {"Type": "EO", "Name": "InvoiceGeneration", "DET": 10, "FTR": 3},
    {"Type": "EO", "Name": "StockReport", "DET": 6, "FTR": 2},

    # EQ (External Queries)
    {"Type": "EQ", "Name": "OrderStatusQuery", "DET": 5, "FTR": 2},
    {"Type": "EQ", "Name": "ProductSearch", "DET": 8, "FTR": 2},
]

df = pd.DataFrame(functions)

# -----------------------------------------------------------
# 3. Визначення рівня складності для кожного типу функції
# -----------------------------------------------------------

def determine_complexity(row):
    t = row["Type"]
    if t in ["ILF", "EIF"]:
        if row["DET"] < 20 and row["RET"] == 1:
            return "Low"
        elif row["DET"] < 50:
            return "Average"
        else:
            return "High"
    else:
        if row["DET"] < 6 and row["FTR"] <= 1:
            return "Low"
        elif row["DET"] < 20:
            return "Average"
        else:
            return "High"

df["Complexity"] = df.apply(determine_complexity, axis=1)
df["Weight"] = df.apply(lambda r: WEIGHTS[r["Type"]][r["Complexity"]], axis=1)
df["FP"] = df["Weight"]

# -----------------------------------------------------------
# 4. Розрахунок нефункціонально скоригованих FP (UFPC)
# -----------------------------------------------------------

UFPC = df["FP"].sum()

# -----------------------------------------------------------
# 5. Фактори впливу (VAF) — табл. 5
# -----------------------------------------------------------

influence_factors = {
    "Data communications": 3,
    "Distributed data processing": 4,
    "Performance": 3,
    "Heavily used configuration": 2,
    "Transaction rate": 3,
    "Online data entry": 4,
    "End-user efficiency": 3,
    "Online update": 3,
    "Complex processing": 4,
    "Reusability": 2,
    "Installation ease": 3,
    "Operational ease": 4,
    "Multiple sites": 2,
    "Facilitate change": 3
}

sum_factors = sum(influence_factors.values())
VAF = 0.65 + 0.01 * sum_factors

AFPC = UFPC * VAF

# -----------------------------------------------------------
# 6. Аналіз чутливості (±10% зміна DET або FTR)
# -----------------------------------------------------------

sensitivity = []
for factor in ["DET", "RET", "FTR"]:
    if factor in df.columns:
        for delta in [-0.1, 0.1]:
            df_mod = df.copy()
            df_mod[factor] = (df_mod[factor] * (1 + delta)).astype(int)
            df_mod["Complexity"] = df_mod.apply(determine_complexity, axis=1)
            df_mod["Weight"] = df_mod.apply(lambda r: WEIGHTS[r["Type"]][r["Complexity"]], axis=1)
            UFPC_mod = df_mod["Weight"].sum()
            AFPC_mod = UFPC_mod * VAF
            sensitivity.append({
                "Factor": factor,
                "Change": f"{'+' if delta>0 else ''}{int(delta*100)}%",
                "UFPC": UFPC_mod,
                "AFPC": AFPC_mod
            })
sensitivity_df = pd.DataFrame(sensitivity)

# -----------------------------------------------------------
# 7. Зворотна розробка (Reverse estimation)
# -----------------------------------------------------------

# Наприклад, якщо відомий код (SLOC), оцінюємо FP:
SLOC = 20000
LANG_FACTOR = 53  # припустимо для Java
estimated_FP = SLOC / LANG_FACTOR
estimated_UFPC = estimated_FP / VAF

# -----------------------------------------------------------
# 8. Вивід результатів
# -----------------------------------------------------------

print("=== FUNCTION POINT ANALYSIS RESULTS ===")
print(df[["Type", "Name", "DET", "RET", "FTR", "Complexity", "FP"]])
print("\nUFPC =", UFPC)
print("Sum of influence factors =", sum_factors)
print("VAF =", round(VAF, 3))
print("AFPC =", round(AFPC, 2))
print("\n--- Sensitivity analysis ---")
print(sensitivity_df)
print("\n--- Reverse engineering estimation ---")
print(f"Given SLOC={SLOC}, estimated FP={estimated_FP:.2f}, UFPC={estimated_UFPC:.2f}")
