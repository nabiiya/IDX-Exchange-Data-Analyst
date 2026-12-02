#!/usr/bin/env python
# coding: utf-8

# # Week 10 – ZIP Code Validation
#
# The purpose of this notebook is to standardize ZIP codes
# and identify invalid or unmappable locations for the
# Tableau competitive analysis dashboard.
#
# All existing transactions will be preserved. Records with
# unmappable ZIP codes will only be excluded from geographic
# visualizations.

# In[1]:


import pandas as pd
import numpy as np
import re
from pathlib import Path

df = pd.read_csv(
    "../output/week7_filtered_sold.csv",
    dtype={"PostalCode": "string"},
    low_memory=False
)

print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("Unique ZIP codes:", df["PostalCode"].nunique())
print("Missing ZIP codes:", df["PostalCode"].isna().sum())


# ## ZIP Code Standardization
#
# Standardize ZIP codes to five digits by removing ZIP+4
# extensions and correcting formatting inconsistencies.
# Preserve the original PostalCode column for reference.

# In[2]:


# Standardize ZIP code formatting
def clean_zip(value):
    if pd.isna(value):
        return pd.NA

    value = str(value).strip()

    # Remove decimal formatting
    value = re.sub(r"\.0$", "", value)

    # Standard five-digit ZIP
    if re.fullmatch(r"\d{5}", value):
        return value

    # ZIP+4 without a separator
    if re.fullmatch(r"\d{9}", value):
        return value[:5]

    # ZIP+4 or incomplete hyphenated extension
    if re.fullmatch(r"\d{5}-\d{0,4}", value):
        return value[:5]

    return pd.NA

df["CleanPostalCode"] = df["PostalCode"].apply(clean_zip).astype("string")

print("Original unique ZIP codes:", df["PostalCode"].nunique())
print("Cleaned unique ZIP codes:", df["CleanPostalCode"].nunique())
print("Missing or malformed ZIP codes:", df["CleanPostalCode"].isna().sum())
print("Total records:", len(df))


# ## Geographic Validation
#
# Flag missing, malformed, and out-of-state ZIP codes.
# Check state consistency and preserve all original
# transactions for further analysis.

# In[3]:


# Check California ZIP code range
valid_range = df["CleanPostalCode"].between(
    "90001", "96162"
).fillna(False)

# Check state consistency
valid_state = (
    df["StateOrProvince"]
    .astype("string")
    .str.strip()
    .str.upper()
    .isin(["CA", "CALIFORNIA"])
)

# Create geographic validation flags
df["ZIPFlag"] = np.select(
    [
        df["CleanPostalCode"].isna(),
        ~valid_range,
        ~valid_state
    ],
    [
        "Missing or malformed",
        "Outside California ZIP range",
        "Non-California state"
    ],
    default="Passed preliminary checks"
)

# Display validation results
print(df["ZIPFlag"].value_counts())
print("\nTotal records:", len(df))


# ## Mapping Eligibility
#
# Create a separate ZIP code field for Tableau maps.
# Exclude records that fail preliminary geographic
# validation from the mapping field while preserving
# all transactions for other analyses.

# In[4]:


# Create ZIP code field for Tableau maps
df["ValidMappingZIP"] = df["CleanPostalCode"].where(
    df["ZIPFlag"] == "Passed preliminary checks"
)

# Summarize mapping eligibility
eligible = df["ValidMappingZIP"].notna().sum()
excluded = df["ValidMappingZIP"].isna().sum()

print("Total records:", len(df))
print("Records eligible for mapping:", eligible)
print("Records excluded from mapping:", excluded)
print("Unique mapping ZIP codes:", df["ValidMappingZIP"].nunique())
print(f"Percentage excluded: {excluded / len(df) * 100:.3f}%")


# ## Data Integrity Validation
#
# Verify that ZIP code standardization did not change
# the number of transactions, unique listings, or total
# sales volume in the original dataset.

# In[5]:


# Load original dataset for comparison
original = pd.read_csv(
    "../output/week7_filtered_sold.csv",
    dtype={"PostalCode": "string"},
    low_memory=False
)

# Compare original and updated datasets
print("Original records:", len(original))
print("Updated records:", len(df))

print("\nOriginal sales volume:", f"${original['ClosePrice'].sum():,.2f}")
print("Updated sales volume:", f"${df['ClosePrice'].sum():,.2f}")

# Verify that all original columns remain unchanged
assert len(original) == len(df)
assert original.equals(df[original.columns])

print("\nData integrity checks passed.")


# ## Export Validated Dataset
#
# Export the updated dataset and ZIP code exceptions
# for Tableau visualization and documentation.
# The original dataset remains unchanged.

# In[6]:


# Export updated dataset
df.to_csv(
    "../output/week10_sold_mapready.csv",
    index=False
)

# Export records excluded from mapping
exceptions = df.loc[
    df["ValidMappingZIP"].isna(),
    [
        "PostalCode",
        "CleanPostalCode",
        "City",
        "CountyOrParish",
        "StateOrProvince",
        "ZIPFlag"
    ]
]

exceptions.to_csv(
    "../output/week10_zip_exceptions.csv",
    index=False
)

print("Updated dataset exported:", len(df), "records")
print("ZIP exceptions exported:", len(exceptions), "records")


# In[7]:


# ZIP codes not recognized by Tableau
tableau_unknown = [
    "90360", "90365", "90420", "90470",
    "90524", "90612", "90708", "90902",
    "91002", "91170", "91332", "91336",
    "91586", "91683", "91707", "91719",
    "91727", "91760", "91870", "92015",
    "92326", "92367", "92370", "92440",
    "92454", "92465", "92499", "92526",
    "92534", "92538", "92569", "92579",
    "92608", "92666", "92667", "92680",
    "92689", "92695", "92730", "92765",
    "92810", "92849", "92926", "92931",
    "92940", "92951", "93176", "93350",
    "93466", "93506", "93567", "93807",
    "94013", "94355", "94838", "94840"
]

# Flag ZIP codes not recognized by Tableau
unrecognized = (
    df["CleanPostalCode"].isin(tableau_unknown)
    & df["ZIPFlag"].eq("Passed preliminary checks")
)

df.loc[unrecognized, "ZIPFlag"] = "Unrecognized by Tableau"

# Update mapping eligibility
df["ValidMappingZIP"] = df["CleanPostalCode"].where(
    df["ZIPFlag"] == "Passed preliminary checks"
)

# Final validation summary
print("Unrecognized ZIP codes:", len(tableau_unknown))
print(df["ZIPFlag"].value_counts())

print("\nTotal records:", len(df))
print("Mappable records:", df["ValidMappingZIP"].notna().sum())
print("Unmappable records:", df["ValidMappingZIP"].isna().sum())

print(f"Percentage excluded from maps: "
      f"{df['ValidMappingZIP'].isna().mean() * 100:.3f}%")


# In[8]:


# Export final validated dataset
assert original.equals(df[original.columns])

df.to_csv(
    "../output/week10_sold_mapready.csv",
    index=False
)

# Export final ZIP exceptions
exceptions = df.loc[
    df["ValidMappingZIP"].isna(),
    [
        "PostalCode",
        "CleanPostalCode",
        "City",
        "CountyOrParish",
        "StateOrProvince",
        "ZIPFlag"
    ]
]

exceptions.to_csv(
    "../output/week10_zip_exceptions.csv",
    index=False
)

print("Data integrity checks passed.")
print("Updated dataset exported:", len(df))
print("ZIP exceptions exported:", len(exceptions))