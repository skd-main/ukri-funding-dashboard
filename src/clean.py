"""
clean_ukri.py
-------------
Cleans and preprocesses the UKRI dataset for Power BI analysis.
Source data: data/raw/ukri_projects_raw.csv
Output: data/processed/ukri_projects_clean.csv
"""

from pathlib import Path
import pandas as pd

df = pd.read_csv('data/raw/ukri_projects_raw.csv')

# ── Drop unusable columns ──────────────────────────────────────────────────────
df = df.drop(columns=['PIOtherNames', 'StudentOtherNames', 'ExpenditurePounds'])

# ── Flag funding status ────────────────────────────────────────────────────────
df['funding_status'] = 'recorded'
df.loc[df['AwardPounds'].isna(), 'funding_status'] = 'unknown'
df.loc[(df['AwardPounds'] == 0) & (df['ProjectCategory'] == 'Studentship'), 'funding_status'] = 'studentship'
df.loc[(df['AwardPounds'] == 0) & (df['ProjectCategory'] != 'Studentship'), 'funding_status'] = 'zero_recorded'
df['AwardPounds'] = df['AwardPounds'].fillna(0)

# ── Parse dates ────────────────────────────────────────────────────────────────
df['StartDate'] = pd.to_datetime(df['StartDate'], dayfirst=True, errors='coerce')
df['EndDate'] = pd.to_datetime(df['EndDate'], dayfirst=True, errors='coerce')

# ── Check duplicates ───────────────────────────────────────────────────────────
dupes = df['ProjectId'].duplicated().sum()
print(f"\nDuplicate ProjectIds: {dupes}")

# ── Drop null titles ───────────────────────────────────────────────────────────
df = df.dropna(subset=['Title'])

# ── Add StartYear ──────────────────────────────────────────────────────────────
df['StartYear'] = df['StartDate'].dt.year

# ── Flag null region ───────────────────────────────────────────────────────────
df['Region'] = df['Region'].fillna('Unknown')

# ── Rename columns ─────────────────────────────────────────────────────────────
df.columns = df.columns.str.replace(' ', '_').str.lower()

# ── Save ───────────────────────────────────────────────────────────────────────
df.to_csv('data/processed/ukri_projects_clean.csv', index=False)
print(f"Cleaned dataset: {df.shape}")
print(f"\nFunding status breakdown:")
print(df['funding_status'].value_counts())