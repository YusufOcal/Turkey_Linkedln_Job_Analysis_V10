import pandas as pd
import numpy as np
from datetime import datetime

# Investigate Recruiter Name Duplicates vs Actual Duplicates
print("=== RECRUITER DUPLICATE INVESTIGATION ===")
print(f"Investigation Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("Checking if similar names represent same person or different people")

# Load dataset
df = pd.read_csv('dataset_isPremium_deleted.csv')
print(f"\nDATASET INFO:")
print(f"Shape: {df.shape}")
print(f"Total records: {len(df)}")

# Focus on non-null recruiter names
recruiter_data = df[df['recruiter/name'].notna()].copy()
print(f"Records with recruiter names: {len(recruiter_data)}")

# Get all recruiter-related columns
recruiter_columns = [col for col in df.columns if 'recruiter' in col.lower()]
print(f"\nRecruiter columns to compare: {recruiter_columns}")

print(f"\n" + "="*70)
print("DUPLICATE INVESTIGATION METHODOLOGY")
print("="*70)
print("1. Group by normalized recruiter names")
print("2. For each group with multiple variations:")
print("   - Compare all recruiter fields")
print("   - Determine if same person or different people")
print("3. Classify as TRUE DUPLICATES vs NAME COINCIDENCE")

# Normalize names for grouping
def normalize_name(name):
    """Normalize name by removing whitespace and converting to lowercase"""
    if pd.isna(name):
        return None
    return str(name).lower().strip().replace('\xa0', ' ').replace('  ', ' ')

recruiter_data['normalized_name'] = recruiter_data['recruiter/name'].apply(normalize_name)

# Group by normalized names
name_groups = recruiter_data.groupby('normalized_name')

print(f"\n" + "="*70)
print("DETAILED DUPLICATE ANALYSIS")
print("="*70)

true_duplicates = []
name_coincidences = []
analysis_results = []

for normalized_name, group in name_groups:
    if len(group) > 1:  # Only check groups with multiple records
        
        # Get unique variations of the name
        name_variations = group['recruiter/name'].unique()
        
        print(f"\n📊 ANALYZING: '{normalized_name}'")
        print(f"   Variations found: {len(name_variations)}")
        print(f"   Total records: {len(group)}")
        
        # Display name variations
        for i, variation in enumerate(name_variations, 1):
            count = (group['recruiter/name'] == variation).sum()
            print(f"   {i}. '{variation}' ({count} records)")
        
        # Compare recruiter profile data for this name
        print(f"\n   PROFILE DATA COMPARISON:")
        
        # Check each recruiter field for consistency
        field_consistency = {}
        
        for col in recruiter_columns:
            if col != 'recruiter/name' and col in group.columns:
                unique_values = group[col].dropna().unique()
                field_consistency[col] = {
                    'unique_count': len(unique_values),
                    'values': list(unique_values)[:3],  # Show first 3 values
                    'all_same': len(unique_values) <= 1
                }
        
        # Determine if this is true duplicate or name coincidence
        all_fields_consistent = all(info['all_same'] for info in field_consistency.values())
        
        if all_fields_consistent:
            classification = "TRUE DUPLICATE"
            true_duplicates.append({
                'normalized_name': normalized_name,
                'variations': list(name_variations),
                'record_count': len(group),
                'reason': 'All recruiter fields identical'
            })
        else:
            classification = "NAME COINCIDENCE"
            name_coincidences.append({
                'normalized_name': normalized_name,
                'variations': list(name_variations),
                'record_count': len(group),
                'reason': 'Different recruiter profile data'
            })
        
        print(f"   CLASSIFICATION: {classification}")
        
        # Show field-by-field analysis
        for field, info in field_consistency.items():
            status = "✅ CONSISTENT" if info['all_same'] else "❌ DIFFERENT"
            print(f"     {field}: {status} ({info['unique_count']} unique values)")
            if not info['all_same'] and len(info['values']) > 1:
                print(f"       Sample values: {info['values']}")
        
        analysis_results.append({
            'normalized_name': normalized_name,
            'classification': classification,
            'name_variations': len(name_variations),
            'total_records': len(group),
            'field_consistency': field_consistency
        })

print(f"\n" + "="*70)
print("INVESTIGATION SUMMARY")
print("="*70)

print(f"\nTOTAL GROUPS ANALYZED: {len(analysis_results)}")
print(f"TRUE DUPLICATES: {len(true_duplicates)}")
print(f"NAME COINCIDENCES: {len(name_coincidences)}")

if true_duplicates:
    print(f"\n🚨 TRUE DUPLICATE CASES:")
    total_duplicate_records = 0
    for i, dup in enumerate(true_duplicates[:10], 1):  # Show first 10
        total_duplicate_records += dup['record_count']
        print(f"  {i}. '{dup['normalized_name']}'")
        print(f"     Name variations: {len(dup['variations'])}")
        print(f"     Total records: {dup['record_count']}")
        print(f"     Reason: {dup['reason']}")
        print(f"     Variations: {dup['variations'][:3]}...")  # Show first 3
    
    print(f"\nTRUE DUPLICATE STATISTICS:")
    print(f"  Total duplicate records: {total_duplicate_records}")
    print(f"  Potential records to remove: {total_duplicate_records - len(true_duplicates)}")
    print(f"  Memory/storage savings potential: Significant")

if name_coincidences:
    print(f"\n✅ NAME COINCIDENCE CASES:")
    for i, coin in enumerate(name_coincidences[:5], 1):  # Show first 5
        print(f"  {i}. '{coin['normalized_name']}'")
        print(f"     Different people with similar names")
        print(f"     Records: {coin['record_count']}")

# Detailed example analysis
if analysis_results:
    print(f"\n" + "="*70)
    print("DETAILED EXAMPLE ANALYSIS")
    print("="*70)
    
    # Pick the first case for detailed analysis
    example = analysis_results[0]
    normalized_name = example['normalized_name']
    example_group = name_groups.get_group(normalized_name)
    
    print(f"\nEXAMPLE: '{normalized_name}'")
    print(f"Classification: {example['classification']}")
    print(f"Records: {len(example_group)}")
    
    print(f"\nSAMPLE RECORDS COMPARISON:")
    
    # Show first few records with key fields
    key_fields = ['recruiter/name', 'recruiter/headline', 'recruiter/profileUrl', 'recruiter/primaryInsight']
    available_fields = [field for field in key_fields if field in example_group.columns]
    
    sample_records = example_group[available_fields].head(3)
    for idx, (_, record) in enumerate(sample_records.iterrows(), 1):
        print(f"\n  Record {idx}:")
        for field in available_fields:
            value = record[field]
            if pd.isna(value):
                value = "NULL"
            elif len(str(value)) > 50:
                value = str(value)[:47] + "..."
            print(f"    {field}: {value}")

# Business impact assessment
print(f"\n" + "="*70)
print("BUSINESS IMPACT ASSESSMENT")
print("="*70)

total_analyzed_records = sum(result['total_records'] for result in analysis_results)
true_duplicate_records = sum(dup['record_count'] for dup in true_duplicates)

print(f"IMPACT ANALYSIS:")
print(f"  Records in multi-name groups: {total_analyzed_records}")
print(f"  True duplicate records: {true_duplicate_records}")
print(f"  Name coincidence records: {total_analyzed_records - true_duplicate_records}")

if true_duplicate_records > 0:
    duplicate_percentage = (true_duplicate_records / len(recruiter_data)) * 100
    print(f"  Duplicate rate: {duplicate_percentage:.2f}% of recruiter records")
    
    print(f"\nRECOMMENDATION:")
    if duplicate_percentage > 5:
        print("  🎯 HIGH PRIORITY: Significant duplicate issue - clean immediately")
    elif duplicate_percentage > 1:
        print("  📝 MEDIUM PRIORITY: Moderate duplicates - consider cleaning")
    else:
        print("  ✅ LOW PRIORITY: Minimal duplicates - current format acceptable")
else:
    print(f"\nRECOMMENDATION:")
    print("  ✅ NO TRUE DUPLICATES FOUND")
    print("  📝 Similar names are different people")
    print("  💡 Name variations are formatting issues, not duplicates")
    print("  🎯 Focus on formatting standardization instead of deduplication")

print(f"\n" + "="*70)
print("INVESTIGATION COMPLETED")
print("="*70)
print(f"Result: {'True duplicates found' if true_duplicates else 'No true duplicates - only name formatting variations'}")
print("Ready for next action based on findings")
print("="*70) 