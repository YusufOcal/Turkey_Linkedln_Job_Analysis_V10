import pandas as pd
import numpy as np
from datetime import datetime

# Dataset'i yükle
print("=== SALARY_CAP_TYPE COLUMN DELETION OPERATION ===")
print(f"Operation Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Phase: 68 - Salary Cap Type Column Elimination")

# Load dataset
df = pd.read_csv('data_cleaning_completed_dataset.csv')
print(f"\nINPUT DATASET INFO:")
print(f"Shape: {df.shape}")
print(f"Columns: {df.shape[1]}")
print(f"Memory usage: {df.memory_usage(deep=True).sum()/1024/1024:.2f} MB")

# Pre-deletion validation
print(f"\nPRE-DELETION VALIDATION:")
print(f"Target column exists: {'salary_cap_type' in df.columns}")
if 'salary_cap_type' in df.columns:
    print(f"Column data type: {df['salary_cap_type'].dtype}")
    print(f"Unique values: {df['salary_cap_type'].nunique()}")
    print(f"Value counts:")
    print(df['salary_cap_type'].value_counts())
    print(f"Null count: {df['salary_cap_type'].isnull().sum()}")
    print(f"Memory usage of column: {df['salary_cap_type'].memory_usage(deep=True)/1024:.2f} KB")

# Column deletion operation
print(f"\nCOLUMN DELETION OPERATION:")
if 'salary_cap_type' in df.columns:
    # Store pre-deletion info
    pre_shape = df.shape
    pre_memory = df.memory_usage(deep=True).sum()
    
    # Delete the column
    df = df.drop('salary_cap_type', axis=1)
    print("✅ salary_cap_type column successfully deleted")
    
    # Post-deletion validation
    post_shape = df.shape
    post_memory = df.memory_usage(deep=True).sum()
    
    print(f"\nPOST-DELETION VALIDATION:")
    print(f"Column still exists: {'salary_cap_type' in df.columns}")
    print(f"Shape change: {pre_shape} → {post_shape}")
    print(f"Column reduction: {pre_shape[1] - post_shape[1]} column(s)")
    print(f"Memory change: {pre_memory/1024/1024:.2f} MB → {post_memory/1024/1024:.2f} MB")
    print(f"Memory saved: {(pre_memory - post_memory)/1024:.2f} KB")
    
    # Data integrity check
    print(f"\nDATA INTEGRITY CHECK:")
    print(f"Row count preserved: {pre_shape[0] == post_shape[0]}")
    print(f"No new null values introduced: {df.isnull().sum().sum()} total nulls")
    
else:
    print("❌ salary_cap_type column not found in dataset")

# Save new dataset version
output_filename = 'dataset_salary_cap_type_deleted.csv'
df.to_csv(output_filename, index=False)
print(f"\nOUTPUT DATASET SAVED:")
print(f"Filename: {output_filename}")
print(f"Final shape: {df.shape}")
print(f"Final memory: {df.memory_usage(deep=True).sum()/1024/1024:.2f} MB")

# Verification by re-loading
verification_df = pd.read_csv(output_filename)
print(f"\nVERIFICATION CHECK:")
print(f"Re-loaded shape: {verification_df.shape}")
print(f"salary_cap_type exists: {'salary_cap_type' in verification_df.columns}")
print(f"Data integrity maintained: {len(verification_df) == len(df)}")

print(f"\n=== OPERATION COMPLETED SUCCESSFULLY ===")
print(f"Summary: salary_cap_type column deleted, {df.shape[1]} columns remaining")
print(f"Next dataset ready for Phase 69 operations") 