import pandas as pd
import numpy as np
from datetime import datetime

# Phase 71: Connection Type to Network Level Transformation
print("=== CONNECTION TYPE TO NETWORK LEVEL TRANSFORMATION ===")
print(f"Operation Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Phase: 71 - Categorical Value Transformation & Semantic Enhancement")

# Load dataset from Phase 70
df = pd.read_csv('dataset_columns_renamed.csv')
print(f"\nINPUT DATASET INFO:")
print(f"Source: dataset_columns_renamed.csv (Phase 70 output)")
print(f"Shape: {df.shape}")
print(f"Columns: {df.shape[1]}")
print(f"Memory usage: {df.memory_usage(deep=True).sum()/1024/1024:.2f} MB")

# Analyze current recruiter/connectionType column
print(f"\nSOURCE COLUMN ANALYSIS:")
print("=" * 60)
print(f"Target column: recruiter/connectionType")
print(f"Data type: {df['recruiter/connectionType'].dtype}")
print(f"Null count: {df['recruiter/connectionType'].isna().sum()} ({(df['recruiter/connectionType'].isna().sum()/len(df)*100):.1f}%)")
print(f"Unique values: {df['recruiter/connectionType'].nunique()}")

print(f"\nCurrent value distribution:")
current_dist = df['recruiter/connectionType'].value_counts(dropna=False)
for value, count in current_dist.items():
    percentage = (count / len(df)) * 100
    if pd.isna(value):
        print(f"  NULL: {count:,} records ({percentage:.2f}%)")
    else:
        print(f"  '{value}': {count:,} records ({percentage:.2f}%)")

# Define semantic mapping
print(f"\nSEMANTIC TRANSFORMATION MAPPING:")
print("=" * 60)

connection_mapping = {
    '1st': 'Immediate_Network',      # 1st degree - Very close, direct contact
    '2nd': 'Close_Network',          # 2nd degree - Close through mutual connection
    '3rd': 'Distant_Network',        # 3rd degree - Distant but reachable
    '3rd+': 'Very_Distant_Network',  # 3rd+ degree - Very distant connection
    'OUT_OF_NETWORK': 'No_Network_Connection', # Outside network entirely
    'NOT_APPLICABLE': 'Network_Unknown'      # When recruiter network info missing
}

print("Transformation mapping:")
for original, semantic in connection_mapping.items():
    print(f"  '{original}' → '{semantic}'")

# Check what values actually exist in data
print(f"\nACTUAL VALUES VALIDATION:")
actual_values = set(df['recruiter/connectionType'].dropna().unique())
print(f"Values found in data: {actual_values}")

# Only map values that actually exist
existing_mapping = {k: v for k, v in connection_mapping.items() if k in actual_values}
print(f"Applicable mappings: {existing_mapping}")

# Create new semantic column
print(f"\nNEW COLUMN CREATION:")
print("=" * 60)

new_column_name = 'recruiter_network_level'
print(f"New column name: '{new_column_name}'")

# Initialize new column with NaN
df[new_column_name] = np.nan

# Apply transformation mapping
transformation_stats = {}
for original_value, semantic_value in existing_mapping.items():
    mask = df['recruiter/connectionType'] == original_value
    count = mask.sum()
    df.loc[mask, new_column_name] = semantic_value
    transformation_stats[original_value] = count
    print(f"✅ Transformed '{original_value}' → '{semantic_value}': {count:,} records")

# Handle null values with business logic
null_mask = df['recruiter/connectionType'].isna()
null_count = null_mask.sum()

# Business logic for null handling
print(f"\nNULL VALUE HANDLING:")
print("=" * 60)
print(f"Original null count: {null_count:,}")

# Strategy: If recruiter/name exists but connectionType is null -> 'No_Connection'
# If no recruiter info at all -> 'Unknown'
if 'recruiter/name' in df.columns:
    has_recruiter_name = df['recruiter/name'].notna()
    
    # Case 1: Has recruiter name but no connection type -> No_Network_Connection
    mask_has_name_no_connection = has_recruiter_name & df['recruiter/connectionType'].isna()
    count_no_connection = mask_has_name_no_connection.sum()
    df.loc[mask_has_name_no_connection, new_column_name] = 'No_Network_Connection'
    
    # Case 2: No recruiter name -> Network_Unknown
    mask_no_recruiter = ~has_recruiter_name & df['recruiter/connectionType'].isna()
    count_unknown = mask_no_recruiter.sum()
    df.loc[mask_no_recruiter, new_column_name] = 'Network_Unknown'
    
    print(f"✅ Null with recruiter name → 'No_Network_Connection': {count_no_connection:,} records")
    print(f"✅ Null without recruiter → 'Network_Unknown': {count_unknown:,} records")
else:
    # If recruiter/name doesn't exist, all nulls become 'Network_Unknown'
    df.loc[null_mask, new_column_name] = 'Network_Unknown'
    print(f"✅ All nulls → 'Network_Unknown': {null_count:,} records")

# Verify transformation
print(f"\nTRANSFORMATION VERIFICATION:")
print("=" * 60)

new_dist = df[new_column_name].value_counts(dropna=False)
print(f"New column value distribution:")
for value, count in new_dist.items():
    percentage = (count / len(df)) * 100
    if pd.isna(value):
        print(f"  NULL: {count:,} records ({percentage:.2f}%)")
    else:
        print(f"  '{value}': {count:,} records ({percentage:.2f}%)")

# Verify no data loss
original_non_null = df['recruiter/connectionType'].notna().sum()
new_non_null = df[new_column_name].notna().sum()
print(f"\nData integrity check:")
print(f"Original non-null count: {original_non_null:,}")
print(f"New non-null count: {new_non_null:,}")
print(f"Data completeness improvement: {new_non_null - original_non_null:,} records")

# Convert to categorical for memory efficiency
print(f"\nCATEGORICAL OPTIMIZATION:")
print("=" * 60)

# Define category order (from closest to farthest network proximity)
category_order = ['Immediate_Network', 'Close_Network', 'Distant_Network', 'Very_Distant_Network', 'No_Network_Connection', 'Network_Unknown']

# Convert to ordered categorical
df[new_column_name] = pd.Categorical(
    df[new_column_name], 
    categories=category_order, 
    ordered=True
)

print(f"✅ Converted to ordered categorical")
print(f"Category order: {category_order}")
print(f"Memory optimization: object → category dtype")

# Memory usage comparison
old_memory = df['recruiter/connectionType'].memory_usage(deep=True) / 1024
new_memory = df[new_column_name].memory_usage(deep=True) / 1024
print(f"Memory usage comparison:")
print(f"  Original column: {old_memory:.2f} KB")
print(f"  New column: {new_memory:.2f} KB")
print(f"  Memory change: {new_memory - old_memory:.2f} KB")

# Delete original column
print(f"\nORIGINAL COLUMN DELETION:")
print("=" * 60)

pre_delete_shape = df.shape
pre_delete_columns = df.columns.tolist()

# Delete the original column
if 'recruiter/connectionType' in df.columns:
    df = df.drop('recruiter/connectionType', axis=1)
    print("✅ Original 'recruiter/connectionType' column deleted")
else:
    print("⚠️ Original column not found")

post_delete_shape = df.shape
post_delete_columns = df.columns.tolist()

print(f"Shape change: {pre_delete_shape} → {post_delete_shape}")
print(f"Column count change: {len(pre_delete_columns)} → {len(post_delete_columns)}")
print(f"Net column change: {len(post_delete_columns) - len(pre_delete_columns)}")

# Final validation
print(f"\nFINAL VALIDATION:")
print("=" * 60)

print(f"✅ New column exists: {new_column_name in df.columns}")
print(f"✅ Old column removed: {'recruiter/connectionType' not in df.columns}")
print(f"✅ Data type optimized: {df[new_column_name].dtype}")
print(f"✅ Null handling complete: {df[new_column_name].isna().sum()} nulls remaining")

# Save transformed dataset
output_filename = 'dataset_network_level_transformed.csv'
df.to_csv(output_filename, index=False)
print(f"\nOUTPUT DATASET SAVED:")
print("=" * 60)
print(f"Filename: {output_filename}")
print(f"Final shape: {df.shape}")
print(f"Final memory: {df.memory_usage(deep=True).sum()/1024/1024:.2f} MB")

# Final verification through re-loading
print(f"\nFINAL VERIFICATION:")
print("=" * 60)
verification_df = pd.read_csv(output_filename)
print(f"Re-loaded dataset shape: {verification_df.shape}")
print(f"New column exists: {new_column_name in verification_df.columns}")
print(f"Old column absent: {'recruiter/connectionType' not in verification_df.columns}")

# Business value summary
print(f"\nBUSINESS VALUE ENHANCEMENT:")
print("=" * 60)
print(f"✅ Semantic clarity: Number-based → Word-based categories")
print(f"✅ Business interpretation: Clear meaning for each level")
print(f"✅ Data completeness: Improved null handling with business logic")
print(f"✅ Memory efficiency: Categorical optimization")
print(f"✅ Analysis readiness: Ordered categorical for distance analysis")

# Prepare summary for next phase
print(f"\n" + "="*70)
print("PHASE 71 COMPLETED SUCCESSFULLY")
print("="*70)
print(f"Operation: Connection type semantic transformation")
print(f"Original column: recruiter/connectionType (deleted)")
print(f"New column: {new_column_name} (semantic + categorical)")
print(f"Transformation: 5 semantic categories with business logic")
print(f"Enhancement: Improved data completeness and interpretability")
print(f"Next dataset: {output_filename}")
print(f"Ready for: Phase 72 operations")
print("="*70) 