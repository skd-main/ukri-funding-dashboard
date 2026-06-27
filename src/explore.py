"""
explore_ukri.py
---------------
Initial exploration of the UKRI Gateway to Research dataset.
Source: https://gtr.ukri.org/search/project?term=*
Downloaded: June 2026

Dataset: 174,405 projects, 25 columns
Run this script to see full output.
"""

import pandas as pd

df = pd.read_csv('data/raw/ukri_projects_raw.csv')

# ── Dataset shape ──────────────────────────────────────────────────────────────
print("SHAPE (rows, columns):")
print(df.shape)

# ── Column names ───────────────────────────────────────────────────────────────
print("\nCOLUMNS:")
print(df.columns.tolist())

# ── Missing values per column ──────────────────────────────────────────────────
print("\nMISSING VALUES:")
print(df.isnull().sum())

# ── Funding amount distribution ────────────────────────────────────────────────
print("\nAWARD POUNDS - Summary statistics:")
print(df['AwardPounds'].describe())

# ── Sample rows ────────────────────────────────────────────────────────────────
print("\nFIRST 5 ROWS:")
print(df.head())

# ── Projects with zero funding ───────────────────────────────────────────────
zero_funding = df[df['AwardPounds'] == 0]
print("\nZERO FUNDING - By organisation:")
print(zero_funding['FundingOrgName'].value_counts())

# ── Projects with zero funding - category ───────────────────────────────────────────────
print("\nZERO FUNDING - By project category:")
print(zero_funding['ProjectCategory'].value_counts())