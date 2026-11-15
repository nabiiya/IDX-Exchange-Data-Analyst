#!/usr/bin/env python
# coding: utf-8

# ## Week 8: Preparing Data for Tableau

# In[1]:


import pandas as pd
from pathlib import Path

output_folder = Path("../output")
sold = pd.read_csv(output_folder / "week7_filtered_sold.csv", low_memory=False)
print("Filtered sold records:", len(sold))
print("Columns available:", len(sold.columns))


# In[ ]:


# prepare dates and check the available fields

sold["CloseDate"] = pd.to_datetime(sold["CloseDate"], errors="coerce")

for field in ["ClosePrice", "DaysOnMarket", "CloseToOriginalListRatio"]:
    sold[field] = pd.to_numeric(sold[field], errors="coerce")

# Check the location and agent fields available in the file
check_columns = ["City", "CountyOrParish", "PostalCode", "PropertySubType", "ListAgentFullName", "ListAgentMlsId", "ListOfficeName"]
for field in check_columns:
    print(field, "available:" , field in sold.columns)

print("Date range:", sold["CloseDate"].min(), "to", sold["CloseDate"].max())


# In[ ]:


#prepare dates and check the available fields

sold["CloseDate"] = pd.to_datetime(sold["CloseDate"], errors="coerce")

for field in ["ClosePrice", "DaysOnMarket", "CloseToOriginalListRatio"]:
    sold[field] = pd.to_numeric(sold[field], errors="coerce")

# Check the location and agent fields available in the file
check_columns = ["City", "CountyOrParish", "PostalCode", "PropertySubType", "ListAgentFullName", "ListAgentMlsId", "ListOfficeName"]
for field in check_columns:
    print(field, "available:" , field in sold.columns)

print("Date range:", sold["CloseDate"].min(), "to", sold["CloseDate"].max())


# In[5]:


#monthly market summary 

group_fields = ["Month", "CountyOrParish", "City", "PostalCode", "PropertySubType"]

sold["Month"] = sold["CloseDate"].dt.to_period("M").dt.to_timestamp()

# Only group by fields that exist in your dataset
location_fields = [c for c in group_fields if c in sold.columns]
monthly_sold = (
    sold.dropna(subset=["Month"])
    .groupby(location_fields, dropna=False)
    .agg(
        MedianClosePrice=("ClosePrice", "median"),
        AverageDaysOnMarket=("DaysOnMarket", "mean"),
        AverageCloseToOriginalListRatio=("CloseToOriginalListRatio", "mean"),
        ClosedSales=("ClosePrice", "size")
    )
    .reset_index()
)
print("Monthly summary rows:", len(monthly_sold))
print(monthly_sold.head())


# In[6]:


#new listings summary

listings_path = output_folder / "combined_listings_residential.csv"
print("Listings file exists:", listings_path.exists())
if not listings_path.exists():
    raise FileNotFoundError("Place combined_listings_residential.csv in the root output folder before continuing.")

listings = pd.read_csv(listings_path, low_memory=False)
print("Listing rows:", len(listings))
print("Available date fields:", [c for c in ["ListingContractDate", "OnMarketDate"] if c in listings.columns])


# In[7]:


listings["ListingContractDate"] = pd.to_datetime(listings["ListingContractDate"], errors="coerce")
listings["Month"] = listings["ListingContractDate"].dt.to_period("M").dt.to_timestamp()
listing_group_fields = [c for c in group_fields if c in listings.columns]

monthly_listings = (
    listings.dropna(subset=["Month"])
    .groupby(listing_group_fields, dropna=False)
    .size()
    .reset_index(name="NewListings")
)
print("Monthly listings summary rows:", len(monthly_listings))
print(monthly_listings.head())


# In[8]:


# save summaries for tableau

sold_path = output_folder / "week8_monthly_sold_summary.csv"
listings_summary_path = output_folder / "week8_monthly_listings_summary.csv"
monthly_sold.to_csv(sold_path, index=False)
monthly_listings.to_csv(listings_summary_path, index=False)
print("Saved:", sold_path)
print("Saved:", listings_summary_path)
print("Sold months:", monthly_sold["Month"].nunique())
print("Listings months:", monthly_listings["Month"].nunique())


# 
# ## Week 8: Findings
# 
# ### Summary
# Prepared the residential MLS data for Tableau to start building housing market dashboards.
# 
# ### Key Findings
# - Started with **348,780 filtered residential sales records** from Week 7.
# - Analyzed sales data from **January 2024 to April 2026**.
# - Created **63,628 monthly sales summary rows** and **76,909 monthly listings summary rows**.
# - Calculated median home prices, average days on market, sale-to-original-list price ratios, and closed sales.
# - Organized the data by month, county, city, zip code, and property subtype.
# - Saved both summary datasets as CSV files for Tableau.
# 
# ### Notes
# - Both datasets cover **28 months**.
# - The listing dataset contained **547,162 records** before creating monthly summaries.
# - The listing agent MLS ID field was unavailable, but listing agent names were available.
# - The data is ready to use for creating Tableau charts.
# 
