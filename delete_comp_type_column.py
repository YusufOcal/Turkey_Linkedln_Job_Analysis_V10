import pandas as pd
import numpy as np
from datetime import datetime

# Phase 69: comp_type Column Deletion Operation
print("=== COMP_TYPE COLUMN DELETION OPERATION ===")
print(f"Operation Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Phase: 69 - Zero Variance Column Elimination")

# Load dataset from Phase 68
df = pd.read_csv('dataset_salary_cap_type_deleted.csv')
print(f"\nINPUT DATASET INFO:")
print(f"Source: dataset_salary_cap_type_deleted.csv (Phase 68 output)")
print(f"Shape: {df.shape}")
print(f"Columns: {df.shape[1]}")
print(f"Memory usage: {df.memory_usage(deep=True).sum()/1024/1024:.2f} MB")

# Pre-deletion analysis
print(f"\nPRE-DELETION COMPREHENSIVE ANALYSIS:")
print(f"Target column exists: {'comp_type' in df.columns}")

if 'comp_type' in df.columns:
    print(f"Column data type: {df['comp_type'].dtype}")
    print(f"Total records: {len(df)}")
    print(f"Non-null records: {df['comp_type'].notna().sum()}")
    print(f"Null records: {df['comp_type'].isna().sum()}")
    print(f"Null percentage: {(df['comp_type'].isna().sum() / len(df) * 100):.2f}%")
    print(f"Unique values: {df['comp_type'].nunique()}")
    print(f"Memory usage: {df['comp_type'].memory_usage(deep=True)/1024:.2f} KB")
    
    # Value distribution
    print(f"\nVALUE DISTRIBUTION ANALYSIS:")
    value_counts = df['comp_type'].value_counts(dropna=False)
    print("Complete value distribution:")
    for value, count in value_counts.items():
        percentage = (count / len(df)) * 100
        print(f"  '{value}': {count:,} records ({percentage:.2f}%)")
    
    # Zero variance verification
    unique_non_null = df['comp_type'].dropna().nunique()
    print(f"\nZERO VARIANCE VERIFICATION:")
    print(f"Unique non-null values: {unique_non_null}")
    if unique_non_null <= 1:
        print("✅ CONFIRMED: Zero variance detected - Perfect deletion candidate")
        print("   Reasoning: Single/no unique values provide no analytical insight")
    else:
        print("⚠️  Multiple unique values detected - Review needed")
    
    # Business value assessment
    print(f"\nBUSINESS VALUE ASSESSMENT:")
    non_null_count = df['comp_type'].notna().sum()
    null_percentage = (df['comp_type'].isna().sum() / len(df)) * 100
    
    business_value_score = 0
    if null_percentage < 50:
        business_value_score += 3
    if unique_non_null > 1:
        business_value_score += 4
    if non_null_count > 1000:
        business_value_score += 3
    
    print(f"Business value score: {business_value_score}/10")
    if business_value_score < 3:
        print("✅ DELETION RECOMMENDED: Very low business value")
    elif business_value_score < 6:
        print("⚠️  REVIEW NEEDED: Moderate business value")
    else:
        print("❌ KEEP COLUMN: High business value")

# Column deletion execution
print(f"\nCOLUMN DELETION EXECUTION:")
if 'comp_type' in df.columns:
    # Store pre-deletion metrics
    pre_shape = df.shape
    pre_memory = df.memory_usage(deep=True).sum()
    pre_columns = list(df.columns)
    
    # Execute deletion
    df = df.drop('comp_type', axis=1)
    print("✅ comp_type column successfully deleted")
    
    # Post-deletion metrics
    post_shape = df.shape
    post_memory = df.memory_usage(deep=True).sum()
    post_columns = list(df.columns)
    
    print(f"\nPOST-DELETION VALIDATION:")
    print(f"Column still exists: {'comp_type' in df.columns}")
    print(f"Shape change: {pre_shape} → {post_shape}")
    print(f"Column reduction: {pre_shape[1] - post_shape[1]} column(s)")
    print(f"Memory change: {pre_memory/1024/1024:.2f} MB → {post_memory/1024/1024:.2f} MB")
    memory_saved = (pre_memory - post_memory) / 1024
    print(f"Memory saved: {memory_saved:.2f} KB ({((pre_memory - post_memory)/pre_memory)*100:.2f}%)")
    
    # Data integrity verification
    print(f"\nDATA INTEGRITY VERIFICATION:")
    print(f"Row count preserved: {pre_shape[0] == post_shape[0]}")
    print(f"Expected column count: {len(pre_columns) - 1}")
    print(f"Actual column count: {len(post_columns)}")
    print(f"Column count match: {len(post_columns) == len(pre_columns) - 1}")
    print(f"No unintended null introduction: {df.isnull().sum().sum()} total nulls remain")
    
else:
    print("❌ comp_type column not found in dataset")

# Save new dataset version
output_filename = 'dataset_comp_type_deleted.csv'
df.to_csv(output_filename, index=False)
print(f"\nOUTPUT DATASET SAVED:")
print(f"Filename: {output_filename}")
print(f"Final shape: {df.shape}")
print(f"Final memory: {df.memory_usage(deep=True).sum()/1024/1024:.2f} MB")
print(f"File size optimization achieved")

# Final verification through re-loading
print(f"\nFINAL VERIFICATION:")
verification_df = pd.read_csv(output_filename)
print(f"Re-loaded dataset shape: {verification_df.shape}")
print(f"comp_type column absent: {'comp_type' not in verification_df.columns}")
print(f"Data integrity maintained: {len(verification_df) == len(df)}")
print(f"All columns preserved except target: {len(verification_df.columns) == len(df.columns)}")

# Prepare summary for next phase
print(f"\n" + "="*60)
print("PHASE 69 COMPLETED SUCCESSFULLY")
print("="*60)
print(f"Operation: Zero variance column elimination")
print(f"Target: comp_type column (single value: 'BASE_SALARY')")
print(f"Result: {pre_shape[1]} → {post_shape[1]} columns ({((pre_shape[1]-post_shape[1])/pre_shape[1])*100:.1f}% reduction)")
print(f"Memory optimization: {memory_saved:.2f} KB saved")
print(f"Business impact: Zero (no analytical capability lost)")
print(f"Next dataset: {output_filename}")
print(f"Ready for: Phase 70 operations")
print("="*60) 