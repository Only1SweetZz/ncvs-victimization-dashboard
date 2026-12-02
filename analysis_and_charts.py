import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 1. Load Raw BJS Percentages Dataset (skipping title header & 10 footnote rows)
raw_path = "Percent of rape_sexual assault victimizations by victim-offender relationship, 1993 to 2024.csv"
df = pd.read_csv(raw_path, skiprows=1, skipfooter=10, engine="python")
df.columns = df.columns.str.strip()

# 2. Standardize Data Types (remove commas from counts & cast numeric fields)
df["Year"] = df["Year"].astype(int)
num_cols = [
    "Number", "Number CI Lower Bound", "Number CI Upper Bound", "Number SE",
    "Percent of rape/sexual assaults", "Percent CI Lower Bound", "Percent CI Upper Bound", "Percent SE"
]
for col in num_cols:
    df[col] = (
        df[col]
        .astype(str)
        .str.replace(",", "", regex=False)
        .replace({"nan": np.nan, "": np.nan})
        .astype(float)
    )

df["Number Flag"] = df["Number Flag"].astype(int)
df["Percent Flag"] = df["Percent Flag"].astype(int)

# Save cleaned dataset
df.to_csv("cleaned_dataset2_percent_victimizations_1993_2024.csv", index=False)

# ---------------------------------------------------------
# Chart 1: Centered 3-Year Rolling Average Share (Top 3)
# ---------------------------------------------------------
top3 = ["Intimate partners", "Well-known/casual acquaintances", "Strangers"]
pivot_pct = df[df["Victim-offender relationship"].isin(top3)].pivot(
    index="Year", columns="Victim-offender relationship", values="Percent of rape/sexual assaults"
)
rolling_pct = pivot_pct.rolling(window=3, center=True).mean().dropna()

plt.figure(figsize=(11, 5.5))
colors_c1 = {
    "Intimate partners": "#1f77b4",
    "Well-known/casual acquaintances": "#ff7f0e",
    "Strangers": "#2ca02c"
}
for rel in top3:
    plt.plot(rolling_pct.index, rolling_pct[rel], label=rel, linewidth=2, color=colors_c1[rel])

plt.title("Victimization Share by Relationship (Centered 3-Year Rolling Average), 1993–2024")
plt.xlabel("Year (center of 3-year window)")
plt.ylabel("Share of rape/sexual assault victimizations (%)")
plt.ylim(0, 52)
plt.xticks(range(1994, 2024, 2), rotation=35)
plt.grid(True, alpha=0.3)
plt.legend(title="Victim-offender relationship", loc="upper right")
plt.tight_layout()
plt.savefig("percent_share_relationship_centered_3yr_rolling_1993_2024.png", dpi=300)
plt.close()

# ---------------------------------------------------------
# Chart 2: Average Annual Victimizations by 5-Year Periods
# ---------------------------------------------------------
bins = [1992, 1997, 2002, 2007, 2012, 2017, 2022, 2024]
labels = ["1993–1997", "1998–2002", "2003–2007", "2008–2012", "2013–2017", "2018–2022", "2023–2024"]
df["Period"] = pd.cut(df["Year"], bins=bins, labels=labels)

categories = [
    "Intimate partners",
    "Other relatives",
    "Well-known/casual acquaintances",
    "Strangers",
    "Don't know relationship",
    "Don't know number of offenders"
]
period_avg = (
    df.groupby(["Period", "Victim-offender relationship"], observed=False)["Number"]
    .mean()
    .unstack()[categories]
)

ax = period_avg.plot(kind="bar", stacked=True, figsize=(11, 5.5), width=0.55)
plt.title("Average Annual Victimizations by Relationship, 5-Year Periods (1993–2024)")
plt.xlabel("Period (final period covers only 2 years)")
plt.ylabel("Average annual victimization count (Number)")
plt.xticks(rotation=25)
plt.grid(axis="y", alpha=0.3)
plt.legend(title="Victim-offender relationship", bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout()
plt.savefig("Average Annual Victimizations by Relationship, 5-Year Periods (1993–2024).png", dpi=300)
plt.close()

# ---------------------------------------------------------
# Chart 3: Intimate Partner Exceptions & Context (1993–2024)
# ---------------------------------------------------------
ip_df = df[df["Victim-offender relationship"] == "Intimate partners"].sort_values("Year")

plt.figure(figsize=(11, 5.5))
plt.plot(ip_df["Year"], ip_df["Number"], marker="o", markersize=4, label="Intimate partner victimizations", color="#1f77b4")

row_2002 = ip_df[ip_df["Year"] == 2002].iloc[0]
row_2006 = ip_df[ip_df["Year"] == 2006].iloc[0]
row_2018 = ip_df[ip_df["Year"] == 2018].iloc[0]

plt.scatter([2002], [row_2002["Number"]], marker="X", s=110, color="#1f77b4", edgecolor="black", zorder=5,
            label=f"2002 low-sample Flag 1 ({int(row_2002['Number']):,})")
plt.axvline(2006, linestyle="--", color="#1f77b4", label="2006 methodological break")
plt.scatter([2018], [row_2018["Number"]], marker="*", s=150, color="#ff7f0e", edgecolor="black", zorder=5,
            label=f"2018 spike ({int(row_2018['Number']):,})")

plt.annotate(f"2002: {int(row_2002['Number']):,}\nFlag 1 — interpret cautiously",
             xy=(2002, row_2002["Number"]), xytext=(1998.5, 5000),
             bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="gray"))
plt.annotate(f"2006 methodological break\n{int(row_2006['Number']):,}",
             xy=(2006, row_2006["Number"]), xytext=(2008, 200000),
             arrowprops=dict(arrowstyle="->"),
             bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="gray"))
plt.annotate(f"2018 spike: {int(row_2018['Number']):,}\nFlag 0",
             xy=(2018, row_2018["Number"]), xytext=(2019.5, 220000),
             arrowprops=dict(arrowstyle="->"),
             bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="gray"))

plt.title("Intimate Partner Victimizations: Exceptions & Context (1993–2024)")
plt.xlabel("Year")
plt.ylabel("Estimated victimization count (Number)")
plt.xticks(range(1993, 2025, 2), rotation=35)
plt.ylim(10000, 275000)
plt.grid(True, alpha=0.3)
plt.legend(loc="upper left")
plt.tight_layout()
plt.savefig("intimate_partner_exception_years_1993_2024.png", dpi=300)
plt.close()

# ---------------------------------------------------------
# Chart 4: Annual Victimization Counts (Top 3 Relationships)
# ---------------------------------------------------------
pivot_num = df[df["Victim-offender relationship"].isin(top3)].pivot(
    index="Year", columns="Victim-offender relationship", values="Number"
)

plt.figure(figsize=(11, 5.5))
for rel, col in [("Intimate partners", "#1f77b4"), ("Strangers", "#ff7f0e"), ("Well-known/casual acquaintances", "#2ca02c")]:
    plt.plot(pivot_num.index, pivot_num[rel], marker="o", markersize=3.5, label=rel, color=col)

plt.title("Rape/Sexual Assault Victimizations by Relationship (1993–2024)")
plt.xlabel("Year")
plt.ylabel("Estimated victimization count (Number)")
plt.xticks(range(1993, 2025, 2), rotation=35)
plt.grid(True, alpha=0.3)
plt.legend(title="Victim-offender relationship", loc="upper right")
plt.tight_layout()
plt.savefig("victimization_counts_relationships_1993_2024.png", dpi=300)
plt.close()
