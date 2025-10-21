# The code computes PM and TM for a set of KSLOC values and prints results.
import math
import pandas as pd

# --- Input sizes (KSLOC) to analyze ---
sizes = [5, 10, 20, 50]  # in KSLOC (thousands of source lines)

# --- Basic COCOMO coefficients (from the provided tables) ---
basic_params = {
    "organic":    {"a": 2.4, "b": 1.05, "c": 2.5, "d": 0.38},
    "semidetached": {"a": 3.0, "b": 1.12, "c": 2.5, "d": 0.35},
    "embedded":   {"a": 3.6, "b": 1.20, "c": 2.5, "d": 0.32},
}

# --- Intermediate COCOMO coefficients (ai, bi) from table 3 ---
intermediate_params = {
    "organic":    {"a": 3.2, "b": 1.05},
    "semidetached": {"a": 3.0, "b": 1.12},
    "embedded":   {"a": 2.8, "b": 1.20},
}
# For intermediate we choose EAF = 1.0 (nominal cost drivers)

# --- COCOMO II parameters (common calibration) ---
A = 2.94
B = 0.91  # baseline exponent
C = 3.67  # schedule multiplier
F = 0.28  # base schedule exponent

# Choose Scale Factors (SF) numeric values from table 5 in the user's text.
# We assume "high novelty" -> PREC = Very Low (6.20). Others nominal.
SF_values = {
    "PREC": 6.20,  # Very Low (high novelty / little precedent)
    "FLEX": 3.04,  # Nominal
    "RESL": 4.24,  # Nominal
    "TEAM": 3.29,  # Nominal
    "PMAT": 4.68,  # Nominal
}
SF_sum = sum(SF_values.values())

# Early Design: choose 7 EMs. For nominal complexity but high novelty we pick plausible EMs:
# We'll use Nominal (1.00) for many; some affected by novelty/complexity set slightly >1.
early_EMs = {
    "PERS": 1.00,   # Personnel capability - nominal
    "PREX": 1.22,   # Personnel experience - Low (novelty reduces experience)
    "RCPX": 1.33,   # Product reliability & complexity - High due to novelty
    "RUSE": 1.00,   # Reusability - nominal
    "PDIF": 1.29,   # Platform difficulty - High for novel platforms
    "FCIL": 1.00,   # Facilities - nominal
    "SCED": 1.00,   # Schedule requirements - nominal
}
EAF_early = math.prod(early_EMs.values())

# Post-Architecture: assume nominal multipliers (EAF=1.0) for a baseline detailed estimate
post_EMs = {
    # use nominal for a baseline detailed case
    "ACAP": 1.00, "AEXP": 1.00, "PCAP": 1.00, "PCON": 1.00,
    "PEXP": 1.00, "LTEX": 1.00, "RELY": 1.00, "DATA": 1.00,
    "CPLX": 1.00, "RUSE": 1.00, "DOCU": 1.00, "TIME": 1.00,
    "STOR": 1.00, "PVOL": 1.00, "TOOL": 1.00, "SITE": 1.00, "SCED": 1.00
}
EAF_post = math.prod(post_EMs.values())

# Helper functions
def basic_cocomo_pm_tm(ksloc, kind):
    p = basic_params[kind]
    pm = p["a"] * (ksloc ** p["b"])
    tm = p["c"] * (pm ** p["d"])
    staff = pm / tm if tm > 0 else float("nan")
    productivity = ksloc / pm if pm > 0 else float("nan")
    return pm, tm, staff, productivity

def intermediate_cocomo_pm_tm(ksloc, kind, eaf=1.0):
    p = intermediate_params[kind]
    pm = p["a"] * (ksloc ** p["b"]) * eaf
    # use same TM form as Basic with c=2.5 and d from basic table for the same kind
    d = basic_params[kind]["d"]
    c = basic_params[kind]["c"]
    tm = c * (pm ** d)
    staff = pm / tm if tm > 0 else float("nan")
    productivity = ksloc / pm if pm > 0 else float("nan")
    return pm, tm, staff, productivity

def cocomo2_effort_schedule(ksloc, eaf, sf_sum, A=A, B=B, C=C, F=F):
    E = B + 0.01 * sf_sum
    effort = A * eaf * (ksloc ** E)  # Person-months
    # Schedule formula common in COCOMO II
    schedule = C * (effort ** (F + 0.2 * (E - B)))
    staff = effort / schedule if schedule > 0 else float("nan")
    productivity = ksloc / effort if effort > 0 else float("nan")
    return effort, schedule, staff, productivity, E

# Build result tables
rows = []
for ks in sizes:
    # Basic: three modes
    for mode in ["organic", "semidetached", "embedded"]:
        pm_b, tm_b, staff_b, prod_b = basic_cocomo_pm_tm(ks, mode)
        rows.append({
            "Model": "Basic COCOMO",
            "Mode/Stage": mode,
            "KSLOC": ks,
            "PM": round(pm_b, 2),
            "TM (months)": round(tm_b, 2),
            "Staff (avg)": round(staff_b, 2),
            "Prod (KSLOC/PM)": round(prod_b, 4)
        })
    # Intermediate (EAF = 1.0 nominal)
    for mode in ["organic", "semidetached", "embedded"]:
        pm_i, tm_i, staff_i, prod_i = intermediate_cocomo_pm_tm(ks, mode, eaf=1.0)
        rows.append({
            "Model": "Intermediate COCOMO",
            "Mode/Stage": mode,
            "KSLOC": ks,
            "PM": round(pm_i, 2),
            "TM (months)": round(tm_i, 2),
            "Staff (avg)": round(staff_i, 2),
            "Prod (KSLOC/PM)": round(prod_i, 4)
        })
    # COCOMO II Early Design (use EAF_early and SF_sum)
    effort_early, sched_early, staff_early, prod_early, E_early = cocomo2_effort_schedule(ks, EAF_early, SF_sum)
    rows.append({
        "Model": "COCOMO II (Early)",
        "Mode/Stage": "Early Design",
        "KSLOC": ks,
        "PM": round(effort_early, 2),
        "TM (months)": round(sched_early, 2),
        "Staff (avg)": round(staff_early, 2),
        "Prod (KSLOC/PM)": round(prod_early, 4)
    })
    # COCOMO II Post-Architecture (use EAF_post and same SF_sum)
    effort_post, sched_post, staff_post, prod_post, E_post = cocomo2_effort_schedule(ks, EAF_post, SF_sum)
    rows.append({
        "Model": "COCOMO II (Post)",
        "Mode/Stage": "Post-Architecture",
        "KSLOC": ks,
        "PM": round(effort_post, 2),
        "TM (months)": round(sched_post, 2),
        "Staff (avg)": round(staff_post, 2),
        "Prod (KSLOC/PM)": round(prod_post, 4)
    })

df = pd.DataFrame(rows)

# Display a concise summary DataFrame to the user

# Also print some example numeric results for KSLOC=10 as quick reference
example_1 = df[df["KSLOC"] == 10].reset_index(drop=True)
print("Короткий приклад результатів для KSLOC = 10 (KSLOC = 10 тисяч рядків):")
print(example_1.to_string(index=False))
