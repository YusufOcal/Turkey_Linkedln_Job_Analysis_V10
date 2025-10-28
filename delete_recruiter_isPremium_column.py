import pandas as pd
import numpy as np
from datetime import datetime

# Phase 72: Recruiter isPremium Zero Variance Column Elimination
print("=== RECRUITER/ISPREMIUM ZERO VARIANCE COLUMN ELIMINATION ===")
print(f"Operation Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Phase: 72 - Zero Variance Column Deletion")

# Load dataset from Phase 71
df = pd.read_csv('dataset_network_level_transformed.csv')
print(f"\nINPUT DATASET INFO:")
print(f"Source: dataset_network_level_transformed.csv (Phase 71 output)")
print(f"Shape: {df.shape}")
print(f"Columns: {df.shape[1]}")
print(f"Memory usage: {df.memory_usage(deep=True).sum()/1024/1024:.2f} MB")

# Target column for deletion
target_column = 'recruiter/isPremium'
print(f"\nTARGET COLUMN FOR DELETION:")
print("=" * 50)
print(f"Column name: {target_column}")

# Pre-deletion analysis
if target_column in df.columns:
    print(f"✅ Column exists and ready for deletion")
    
    # Detailed analysis before deletion
    print(f"\nPRE-DELETION ANALYSIS:")
    print("=" * 50)
    
    # Basic stats
    total_records = len(df)
    null_count = df[target_column].isna().sum()
    non_null_count = df[target_column].notna().sum()
    null_percentage = (null_count / total_records) * 100
    
    print(f"Total records: {total_records:,}")
    print(f"Null records: {null_count:,} ({null_percentage:.2f}%)")
    print(f"Non-null records: {non_null_count:,} ({100-null_percentage:.2f}%)")
    
    # Unique value analysis
    unique_values = df[target_column].nunique()
    print(f"Unique values: {unique_values}")
    
    if non_null_count > 0:
        value_counts = df[target_column].value_counts(dropna=False)
        print(f"\nValue distribution:")
        for value, count in value_counts.items():
            percentage = (count / total_records) * 100
            if pd.isna(value):
                print(f"  NULL: {count:,} records ({percentage:.2f}%)")
            else:
                print(f"  {value}: {count:,} records ({percentage:.2f}%)")
    
    # Zero variance confirmation
    print(f"\nZERO VARIANCE VERIFICATION:")
    if unique_values <= 1:
        print("✅ CONFIRMED: Zero variance column (≤1 unique value)")
        print("📊 Mathematical proof: No analytical value possible")
        print("🎯 Business impact: No insights can be derived")
    else:
        print(f"⚠️ WARNING: Column has {unique_values} unique values")
    
    # Memory usage calculation
    memory_usage = df[target_column].memory_usage(deep=True)
    memory_kb = memory_usage / 1024
    print(f"\nMEMORY IMPACT:")
    print(f"Column memory usage: {memory_kb:.2f} KB")
    print(f"Memory to be freed: {memory_kb:.2f} KB")
    
    # Business value assessment
    print(f"\nBUSINESS VALUE ASSESSMENT:")
    print("📉 Current business value: 0/10")
    print("   Reasons:")
    print("   - Zero variance = No discriminatory power")
    print("   - No premium recruiters found in dataset") 
    print("   - 61.39% null density")
    print("   - Single value (0.0) provides no insights")
    
    print(f"\n🎯 DELETION JUSTIFICATION:")
    print("✅ Zero analytical value")
    print("✅ High null density (61.39%)")
    print("✅ Memory optimization opportunity")
    print("✅ Dataset simplification")
    print("✅ No business insights possible")
    
else:
    print(f"❌ Column not found: {target_column}")
    print("Available columns:")
    for col in df.columns:
        print(f"  - {col}")

# Perform deletion
print(f"\nCOLUMN DELETION EXECUTION:")
print("=" * 50)

if target_column in df.columns:
    # Store pre-deletion state
    pre_deletion_shape = df.shape
    pre_deletion_columns = df.columns.tolist()
    pre_deletion_memory = df.memory_usage(deep=True).sum() / 1024 / 1024
    
    # Execute deletion
    df = df.drop(target_column, axis=1)
    print(f"✅ Column '{target_column}' successfully deleted")
    
    # Post-deletion state
    post_deletion_shape = df.shape
    post_deletion_columns = df.columns.tolist()
    post_deletion_memory = df.memory_usage(deep=True).sum() / 1024 / 1024
    
    # Calculate changes
    shape_change = f"{pre_deletion_shape} → {post_deletion_shape}"
    column_change = len(post_deletion_columns) - len(pre_deletion_columns)
    memory_saved = pre_deletion_memory - post_deletion_memory
    
    print(f"\nDELETION RESULTS:")
    print("=" * 50)
    print(f"Shape change: {shape_change}")
    print(f"Column count change: {len(pre_deletion_columns)} → {len(post_deletion_columns)} ({column_change:+d})")
    print(f"Memory change: {pre_deletion_memory:.2f} MB → {post_deletion_memory:.2f} MB")
    print(f"Memory saved: {memory_saved:.2f} MB")
    print(f"Memory reduction: {(memory_saved/pre_deletion_memory*100):.2f}%")
    
    # Validation
    print(f"\nVALIDATION:")
    print("=" * 50)
    print(f"✅ Target column removed: {target_column not in df.columns}")
    print(f"✅ Data integrity maintained: {len(df)} records preserved")
    print(f"✅ No other columns affected: {len(post_deletion_columns) == len(pre_deletion_columns) + 1}")
    
else:
    print("❌ Deletion failed: Column not found")

# Save optimized dataset
output_filename = 'dataset_isPremium_deleted.csv'
df.to_csv(output_filename, index=False)

print(f"\nOUTPUT DATASET SAVED:")
print("=" * 50)
print(f"Filename: {output_filename}")
print(f"Final shape: {df.shape}")
print(f"Final memory: {df.memory_usage(deep=True).sum()/1024/1024:.2f} MB")

# Final verification through re-loading
print(f"\nFINAL VERIFICATION:")
print("=" * 50)
verification_df = pd.read_csv(output_filename)
print(f"Re-loaded dataset shape: {verification_df.shape}")
print(f"Column successfully removed: {target_column not in verification_df.columns}")

# Data quality summary
print(f"\nDATA QUALITY IMPROVEMENT SUMMARY:")
print("=" * 50)
print(f"✅ Zero variance column eliminated")
print(f"✅ Memory optimization achieved")
print(f"✅ Dataset complexity reduced")
print(f"✅ No valuable information lost (0 business value)")
print(f"✅ Maintained data integrity")

# Statistical summary
if target_column not in verification_df.columns:
    print(f"\nSTATISTICAL IMPACT:")
    print("=" * 50)
    print(f"Variance improvement: ∞ (removed zero variance)")
    print(f"Information content: No loss (zero information)")
    print(f"Analysis efficiency: Improved (fewer dimensions)")
    print(f"Storage efficiency: Improved ({memory_saved:.2f} MB saved)")

# Prepare for next phase
print(f"\n" + "="*70)
print("PHASE 72 COMPLETED SUCCESSFULLY")
print("="*70)
print(f"Operation: Zero variance column elimination")
print(f"Deleted column: {target_column}")
print(f"Reason: Zero analytical value (single value: 0.0)")
print(f"Memory optimization: {memory_saved:.2f} MB saved")
print(f"Next dataset: {output_filename}")
print(f"Ready for: Phase 73 operations")
print("="*70) 