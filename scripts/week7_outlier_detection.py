#!/usr/bin/env python
# coding: utf-8

# ## Week 7: Outlier Detection and Data Quality

# In[1]:


import pandas as pd
from pathlib import Path

input_path = Path("../output/week6_market_metrics.csv")
sold = pd.read_csv(input_path, low_memory=False)
print("Original rows:", len(sold))
print("Original columns:", len(sold.columns))


# In[2]:


# Check the numeric fields 

fields = ["ClosePrice", "LivingArea", "DaysOnMarket"]

for field in fields:
    sold[field] = pd.to_numeric(sold[field], errors="coerce")

print(sold[fields].describe(percentiles=[0.01, 0.25, 0.5, 0.75, 0.99]).round(2))
print("\nMissing values:")
print(sold[fields].isna().sum())


# In[3]:


# Find unusual values with IQR 

flagged = sold.copy()
bounds = []

for field in fields:
    valid = flagged.loc[flagged[field] > 0, field] if field != "DaysOnMarket" else flagged.loc[flagged[field] >= 0, field]
    q1 = valid.quantile(0.25)
    q3 = valid.quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    flagged[field + "_outlier_flag"] = flagged[field].notna() & ((flagged[field] < lower) | (flagged[field] > upper))
    bounds.append({"Field": field, "Q1": q1, "Q3": q3, "LowerLimit": lower, "UpperLimit": upper, "FlaggedRows": int(flagged[field + "_outlier_flag"].sum())})

bounds_table = pd.DataFrame(bounds)
print(bounds_table.round(2).to_string(index=False))


# In[4]:


# Apply basic data quality rules

flagged["invalid_numeric_flag"] = (
    (flagged["ClosePrice"].notna() & (flagged["ClosePrice"] <= 0)) |
    (flagged["LivingArea"].notna() & (flagged["LivingArea"] <= 0)) |
    (flagged["DaysOnMarket"].notna() & (flagged["DaysOnMarket"] < 0))
)

flag_columns = [field + "_outlier_flag" for field in fields]
flagged["any_outlier_flag"] = flagged[flag_columns].any(axis=1)
flagged["missing_key_metric_flag"] = flagged[fields].isna().any(axis=1)
flagged["exclude_from_analysis"] = (
    flagged["any_outlier_flag"] | flagged["invalid_numeric_flag"] | flagged["missing_key_metric_flag"]
)

print("Rows with any IQR outlier:", int(flagged["any_outlier_flag"].sum()))
print("Rows with invalid numeric values:", int(flagged["invalid_numeric_flag"].sum()))
print("Rows missing at least one key metric:", int(flagged["missing_key_metric_flag"].sum()))
print("Total excluded (without double counting):", int(flagged["exclude_from_analysis"].sum()))


# In[5]:


#create the filtered data set 

filtered = flagged.loc[~flagged["exclude_from_analysis"]].copy()

print("Original rows:", len(sold))
print("Full flagged rows:", len(flagged))
print("Filtered rows:", len(filtered))
print("Rows excluded:", len(flagged) - len(filtered))
print("Percent kept:", round(len(filtered) / len(flagged) * 100, 2), "%")


# In[6]:


#compare medians before and after filtering

comparison = pd.DataFrame({
    "BeforeMedian": sold[fields].median(),
    "AfterMedian": filtered[fields].median()
})
comparison["Difference"] = comparison["AfterMedian"] - comparison["BeforeMedian"]
print(comparison.round(2).to_string())


# In[7]:


#save and validate the results 

output_folder = Path("../output")
output_folder.mkdir(parents=True, exist_ok=True)
flagged_path = output_folder / "week7_flagged_sold.csv"
filtered_path = output_folder / "week7_filtered_sold.csv"

assert len(flagged) == len(sold)
assert len(filtered) + int(flagged["exclude_from_analysis"].sum()) == len(sold)
assert not filtered["exclude_from_analysis"].any()
assert flagged.columns.is_unique

flagged.to_csv(flagged_path, index=False)
filtered.to_csv(filtered_path, index=False)
print("Saved:", flagged_path)
print("Saved:", filtered_path)
print("Week 7 validation passed!")


# 
# ## Week 7: Findings
# 
# ### Summary
# Used the IQR method to identify unusual values in home prices, living area, and days on market.
# 
# ### Key Findings
# - Started with **414,054 residential sales records**.
# - Found **65,042 records** with at least one outlier.
# - Excluded **65,274 records** in total, including missing values.
# - Kept **348,780 records (84.24%)** after filtering.
# - Median home price decreased from **$823,000 to $785,000**.
# - Median living area decreased from **1,643 to 1,569 sq ft**.
# - Median days on market decreased from **18 to 16 days**.
# 
# ### Notes
# - Found unusually high values, including a maximum home price of **$989.5 million** and **12,430 days on market**.
# - Kept the original records in a separate flagged dataset instead of permanently deleting them.
# - Saved both the flagged and filtered datasets for future analysis in Tableau.
# 
