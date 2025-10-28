import pandas as pd
import numpy as np
from datetime import datetime

# Phase 70: Column Renaming Optimization Operation
print("=== COLUMN RENAMING OPTIMIZATION OPERATION ===")
print(f"Operation Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Phase: 70 - Column Naming Convention Standardization")

# Load dataset from Phase 69
df = pd.read_csv('dataset_comp_type_deleted.csv')
print(f"\nINPUT DATASET INFO:")
print(f"Source: dataset_comp_type_deleted.csv (Phase 69 output)")
print(f"Shape: {df.shape}")
print(f"Columns: {df.shape[1]}")
print(f"Memory usage: {df.memory_usage(deep=True).sum()/1024/1024:.2f} MB")

# Define column renaming mapping
column_rename_mapping = {
    'salary/formattedBaseSalary': 'salary/formatted',
    'jobWorkplaceTypes/0/localizedName': 'jobWorkplaceTypes'
}

print(f"\nCOLUMN RENAMING MAPPING:")
print("=" * 60)
for old_name, new_name in column_rename_mapping.items():
    print(f"'{old_name}' → '{new_name}'")

# Pre-renaming validation
print(f"\nPRE-RENAMING VALIDATION:")
print("=" * 60)

for old_name, new_name in column_rename_mapping.items():
    column_exists = old_name in df.columns
    print(f"\nTarget Column: '{old_name}'")
    print(f"  Column exists: {column_exists}")
    
    if column_exists:
        print(f"  Data type: {df[old_name].dtype}")
        print(f"  Non-null count: {df[old_name].notna().sum()}")
        print(f"  Null count: {df[old_name].isna().sum()}")
        print(f"  Null percentage: {(df[old_name].isna().sum() / len(df) * 100):.2f}%")
        print(f"  Memory usage: {df[old_name].memory_usage(deep=True)/1024:.2f} KB")
        
        # Sample data preview
        if df[old_name].notna().sum() > 0:
            print(f"  Sample non-null values:")
            sample_values = df[old_name].dropna().head(5)
            for i, val in enumerate(sample_values, 1):
                val_str = str(val)[:50] + "..." if len(str(val)) > 50 else str(val)
                print(f"    {i}. '{val_str}'")
        
        # Check for potential naming conflicts
        if new_name in df.columns:
            print(f"  ⚠️ WARNING: Target name '{new_name}' already exists!")
        else:
            print(f"  ✅ Target name '{new_name}' is available")
    else:
        print(f"  ❌ Column not found in dataset")

# Column renaming execution
print(f"\nCOLUMN RENAMING EXECUTION:")
print("=" * 60)

# Store pre-renaming state
pre_columns = list(df.columns)
pre_shape = df.shape
pre_memory = df.memory_usage(deep=True).sum()

# Execute renaming operation
successful_renames = []
failed_renames = []

for old_name, new_name in column_rename_mapping.items():
    if old_name in df.columns:
        if new_name not in df.columns:
            df = df.rename(columns={old_name: new_name})
            successful_renames.append((old_name, new_name))
            print(f"✅ Successfully renamed: '{old_name}' → '{new_name}'")
        else:
            failed_renames.append((old_name, new_name, "Target name already exists"))
            print(f"❌ Failed to rename: '{old_name}' → '{new_name}' (target exists)")
    else:
        failed_renames.append((old_name, new_name, "Source column not found"))
        print(f"❌ Failed to rename: '{old_name}' → '{new_name}' (source not found)")

# Post-renaming validation
print(f"\nPOST-RENAMING VALIDATION:")
print("=" * 60)

post_columns = list(df.columns)
post_shape = df.shape
post_memory = df.memory_usage(deep=True).sum()

print(f"Operation Summary:")
print(f"  Successful renames: {len(successful_renames)}")
print(f"  Failed renames: {len(failed_renames)}")
print(f"  Shape preservation: {pre_shape == post_shape}")
print(f"  Column count preservation: {len(pre_columns) == len(post_columns)}")
print(f"  Memory preservation: {abs(pre_memory - post_memory) < 1000}")  # Within 1KB tolerance

# Verify renamed columns exist and have correct data
print(f"\nRENAMED COLUMN VERIFICATION:")
print("=" * 60)

for old_name, new_name in successful_renames:
    print(f"\nVerifying: '{new_name}' (formerly '{old_name}')")
    print(f"  Column exists: {new_name in df.columns}")
    print(f"  Old column absent: {old_name not in df.columns}")
    
    if new_name in df.columns:
        print(f"  Data type preserved: {df[new_name].dtype}")
        print(f"  Non-null count: {df[new_name].notna().sum()}")
        print(f"  Null count: {df[new_name].isna().sum()}")
        
        # Data integrity check
        if df[new_name].notna().sum() > 0:
            print(f"  Data integrity: Preserved")
        else:
            print(f"  Data integrity: All null (expected if column was empty)")

# Column naming analysis
print(f"\nCOLUMN NAMING CONVENTION ANALYSIS:")
print("=" * 60)

# Analyze column naming patterns
slash_columns = [col for col in df.columns if '/' in col]
long_columns = [col for col in df.columns if len(col) > 30]
camel_case_columns = [col for col in df.columns if any(c.isupper() for c in col[1:]) and any(c.islower() for c in col)]

print(f"Naming pattern statistics:")
print(f"  Columns with '/' separator: {len(slash_columns)}")
print(f"  Columns longer than 30 chars: {len(long_columns)}")
print(f"  CamelCase columns: {len(camel_case_columns)}")

if slash_columns:
    print(f"\nColumns with '/' separator:")
    for col in slash_columns[:10]:  # Show first 10
        print(f"    '{col}'")

# Save updated dataset
output_filename = 'dataset_columns_renamed.csv'
df.to_csv(output_filename, index=False)
print(f"\nOUTPUT DATASET SAVED:")
print("=" * 60)
print(f"Filename: {output_filename}")
print(f"Final shape: {df.shape}")
print(f"Final memory: {df.memory_usage(deep=True).sum()/1024/1024:.2f} MB")
print(f"Column naming optimization completed")

# Final verification through re-loading
print(f"\nFINAL VERIFICATION:")
print("=" * 60)
verification_df = pd.read_csv(output_filename)
print(f"Re-loaded dataset shape: {verification_df.shape}")

# Verify all renamed columns exist in reloaded dataset
verification_success = True
for old_name, new_name in successful_renames:
    old_exists = old_name in verification_df.columns
    new_exists = new_name in verification_df.columns
    print(f"'{new_name}' exists: {new_exists}, '{old_name}' absent: {not old_exists}")
    if old_exists or not new_exists:
        verification_success = False

print(f"Verification success: {verification_success}")
print(f"Data integrity maintained: {len(verification_df) == len(df)}")

# Performance impact analysis
print(f"\nPERFORMANCE IMPACT ANALYSIS:")
print("=" * 60)

# Column name length optimization
if successful_renames:
    total_chars_before = sum(len(old) for old, new in successful_renames)
    total_chars_after = sum(len(new) for old, new in successful_renames)
    char_savings = total_chars_before - total_chars_after
    
    print(f"Character count optimization:")
    print(f"  Total characters before: {total_chars_before}")
    print(f"  Total characters after: {total_chars_after}")
    print(f"  Character savings: {char_savings} ({((char_savings/total_chars_before)*100):.1f}%)")

# Prepare summary for next phase
print(f"\n" + "="*70)
print("PHASE 70 COMPLETED SUCCESSFULLY")
print("="*70)
print(f"Operation: Column naming convention standardization")
print(f"Successful renames: {len(successful_renames)}")
print(f"Target columns optimized for better usability")
print(f"Naming convention improved: Shorter, cleaner column names")
print(f"Next dataset: {output_filename}")
print(f"Ready for: Phase 71 operations")
print("="*70) 