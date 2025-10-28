#!/usr/bin/env python3
"""
Analyze job_urgency_category column to understand what it represents
"""

import pandas as pd
import numpy as np

def main():
    print("=" * 60)
    print("JOB_URGENCY_CATEGORY COLUMN ANALYSIS")
    print("=" * 60)
    
    # Load the dataset
    df = pd.read_csv('final_dataset_all_cleaned.csv')
    
    print(f"📊 Dataset loaded: {df.shape[0]:,} rows × {df.shape[1]} columns")
    print()
    
    # Check if column exists
    if 'job_urgency_category' not in df.columns:
        print("❌ job_urgency_category column not found in dataset!")
        print("\n📋 Available columns containing 'urgency' or 'job':")
        job_cols = [col for col in df.columns if 'job' in col.lower() or 'urgency' in col.lower()]
        for col in job_cols:
            print(f"   - {col}")
        return
    
    # Analyze the column
    urgency_col = df['job_urgency_category']
    
    print("🔍 JOB_URGENCY_CATEGORY COLUMN PROFILE:")
    print("-" * 40)
    print(f"   Data Type: {urgency_col.dtype}")
    print(f"   Total Records: {len(urgency_col):,}")
    print(f"   Non-null Records: {urgency_col.notna().sum():,} ({urgency_col.notna().sum()/len(urgency_col)*100:.1f}%)")
    print(f"   Null Records: {urgency_col.isna().sum():,} ({urgency_col.isna().sum()/len(urgency_col)*100:.1f}%)")
    print(f"   Unique Values: {urgency_col.nunique()}")
    
    print()
    print("📈 VALUE DISTRIBUTION:")
    print("-" * 40)
    value_counts = urgency_col.value_counts(dropna=False)
    for value, count in value_counts.head(10).items():
        percentage = count / len(urgency_col) * 100
        print(f"   {str(value):20} | {count:6,} records | {percentage:5.1f}%")
    
    if len(value_counts) > 10:
        print(f"   ... and {len(value_counts) - 10} more categories")
    
    print()
    print("📝 SAMPLE VALUES:")
    print("-" * 40)
    sample_values = urgency_col.dropna().head(15).tolist()
    for i, value in enumerate(sample_values, 1):
        print(f"   {i:2}. {value}")
    
    # Check for patterns in the data
    print()
    print("🔍 PATTERN ANALYSIS:")
    print("-" * 40)
    
    non_null_values = urgency_col.dropna()
    if len(non_null_values) > 0:
        # Check for common keywords
        keywords_to_check = ['urgent', 'immediate', 'asap', 'high', 'medium', 'low', 'priority', 
                           'normal', 'standard', 'critical', 'fast', 'quick', 'slow']
        
        for keyword in keywords_to_check:
            count = non_null_values.str.contains(keyword, case=False, na=False).sum()
            if count > 0:
                print(f"   Contains '{keyword}': {count:,} records")
    
    # Try to find the source/related columns
    print()
    print("🔗 POSSIBLE SOURCE ANALYSIS:")
    print("-" * 40)
    
    # Look for related columns
    related_cols = [col for col in df.columns if any(keyword in col.lower() 
                   for keyword in ['urgent', 'priority', 'time', 'deadline', 'date', 'speed'])]
    
    if related_cols:
        print("   Related columns found:")
        for col in related_cols:
            print(f"     - {col}")
    else:
        print("   No obviously related columns found")
    
    # Check correlation with date/time columns
    date_cols = [col for col in df.columns if any(keyword in col.lower() 
                for keyword in ['date', 'time', 'created', 'posted', 'deadline'])]
    
    if date_cols:
        print()
        print("📅 DATE/TIME RELATED COLUMNS:")
        print("-" * 40)
        for col in date_cols:
            non_null_count = df[col].notna().sum()
            print(f"   {col}: {non_null_count:,} non-null values")
    
    print()
    print("💡 LIKELY PURPOSE ANALYSIS:")
    print("-" * 40)
    print("   Based on the column name 'job_urgency_category', this column likely represents:")
    print("   1. Job posting urgency levels (e.g., High, Medium, Low priority)")
    print("   2. Time-based urgency categories (e.g., Immediate, Standard, Flexible)")
    print("   3. Recruiter-defined urgency classifications")
    print("   4. Algorithm-derived urgency scores based on posting patterns")
    
    print()
    print("=" * 60)

if __name__ == "__main__":
    main() 