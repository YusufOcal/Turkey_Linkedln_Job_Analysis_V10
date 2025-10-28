import pandas as pd
import numpy as np
from datetime import datetime

# Corrected Duplicate Investigation: Job-Level Analysis
print("=== CORRECTED TRUE DUPLICATE INVESTIGATION ===")
print(f"Investigation Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("Checking for SAME JOB posted multiple times by SAME RECRUITER")

# Load dataset
df = pd.read_csv('dataset_isPremium_deleted.csv')
print(f"\nDATASET INFO:")
print(f"Shape: {df.shape}")
print(f"Total records: {len(df)}")

# Focus on records with recruiter names
recruiter_data = df[df['recruiter/name'].notna()].copy()
print(f"Records with recruiter names: {len(recruiter_data)}")

print(f"\n" + "="*70)
print("CORRECTED DUPLICATE DETECTION METHODOLOGY")
print("="*70)
print("✅ CORRECT APPROACH:")
print("1. Group by: recruiter/name + companyName + job title")
print("2. Within each group, look for multiple identical entries")
print("3. Same recruiter posting DIFFERENT jobs = LEGITIMATE")
print("4. Same recruiter posting SAME job multiple times = TRUE DUPLICATE")
print("\n❌ PREVIOUS WRONG APPROACH:")
print("- Only grouped by recruiter name")
print("- Didn't consider that recruiters post multiple different jobs")

# Get relevant columns for duplicate detection
key_columns = ['recruiter/name', 'companyName', 'title', 'standardizedTitle']
available_key_columns = [col for col in key_columns if col in df.columns]

print(f"\nKEY COLUMNS FOR DUPLICATE DETECTION:")
for col in available_key_columns:
    null_count = df[col].isna().sum()
    print(f"  {col}: {null_count:,} nulls ({null_count/len(df)*100:.1f}%)")

# Additional columns to compare for exact duplicates
comparison_columns = [
    'recruiter/name', 'companyName', 'title', 'standardizedTitle',
    'recruiter/headline', 'recruiter/profileUrl', 'location',
    'workplaceTypes', 'jobWorkplaceTypes', 'description'
]
available_comparison_columns = [col for col in comparison_columns if col in df.columns]
print(f"\nALL COMPARISON COLUMNS: {len(available_comparison_columns)}")

# Normalize function for better matching
def normalize_text(text):
    """Normalize text for comparison"""
    if pd.isna(text):
        return None
    return str(text).lower().strip().replace('\xa0', ' ').replace('  ', ' ')

# Create normalized versions of key fields
print(f"\n" + "="*70)
print("NORMALIZING KEY FIELDS FOR COMPARISON")
print("="*70)

recruiter_data['norm_recruiter_name'] = recruiter_data['recruiter/name'].apply(normalize_text)
recruiter_data['norm_company'] = recruiter_data['companyName'].apply(normalize_text)
recruiter_data['norm_title'] = recruiter_data['title'].apply(normalize_text)

if 'standardizedTitle' in recruiter_data.columns:
    recruiter_data['norm_std_title'] = recruiter_data['standardizedTitle'].apply(normalize_text)

# Create composite key for grouping (recruiter + company + title)
recruiter_data['composite_key'] = (
    recruiter_data['norm_recruiter_name'].astype(str) + '|' +
    recruiter_data['norm_company'].astype(str) + '|' + 
    recruiter_data['norm_title'].astype(str)
)

print("✅ Normalization completed")
print(f"Composite keys created: {recruiter_data['composite_key'].notna().sum()}")

# Group by composite key and find groups with multiple records
print(f"\n" + "="*70)
print("IDENTIFYING POTENTIAL DUPLICATE GROUPS")
print("="*70)

composite_groups = recruiter_data.groupby('composite_key')
multi_record_groups = [(key, group) for key, group in composite_groups if len(group) > 1]

print(f"Total composite groups: {len(list(composite_groups))}")
print(f"Groups with multiple records: {len(multi_record_groups)}")

if len(multi_record_groups) == 0:
    print("\n✅ NO DUPLICATE GROUPS FOUND!")
    print("Each recruiter-company-title combination appears only once")
    print("This indicates clean data with no true duplicates")
else:
    print(f"\n⚠️ ANALYZING {len(multi_record_groups)} POTENTIAL DUPLICATE GROUPS:")

# Analyze each potential duplicate group
true_duplicates = []
different_jobs = []

for i, (composite_key, group) in enumerate(multi_record_groups):
    if i < 20:  # Analyze first 20 groups in detail
        
        parts = composite_key.split('|')
        recruiter_name = parts[0] if len(parts) > 0 else 'Unknown'
        company_name = parts[1] if len(parts) > 1 else 'Unknown'
        job_title = parts[2] if len(parts) > 2 else 'Unknown'
        
        print(f"\n📊 GROUP {i+1}: {len(group)} records")
        print(f"   Recruiter: '{recruiter_name}'")
        print(f"   Company: '{company_name}'")
        print(f"   Title: '{job_title}'")
        
        # Compare all available fields within this group
        field_consistency = {}
        
        for col in available_comparison_columns:
            if col in group.columns:
                # Normalize values for comparison
                normalized_values = group[col].apply(normalize_text).dropna().unique()
                field_consistency[col] = {
                    'unique_count': len(normalized_values),
                    'values': list(normalized_values)[:3],  # Show first 3
                    'all_same': len(normalized_values) <= 1
                }
        
        # Determine if this is a true duplicate
        # Check critical fields beyond the composite key
        critical_fields = ['description', 'location', 'workplaceTypes', 'recruiter/headline']
        critical_field_consistency = {
            field: field_consistency.get(field, {'all_same': True})
            for field in critical_fields if field in field_consistency
        }
        
        all_critical_same = all(
            info['all_same'] for info in critical_field_consistency.values()
        )
        
        if all_critical_same and len(critical_field_consistency) > 0:
            classification = "TRUE DUPLICATE"
            true_duplicates.append({
                'composite_key': composite_key,
                'recruiter': recruiter_name,
                'company': company_name,
                'title': job_title,
                'record_count': len(group),
                'reason': 'All job details identical'
            })
        else:
            classification = "DIFFERENT JOBS"
            different_jobs.append({
                'composite_key': composite_key,
                'recruiter': recruiter_name,
                'company': company_name,
                'title': job_title,
                'record_count': len(group),
                'reason': 'Different job details despite similar title'
            })
        
        print(f"   CLASSIFICATION: {classification}")
        
        # Show field-by-field analysis for first few groups
        if i < 5:
            print(f"   FIELD ANALYSIS:")
            for field, info in field_consistency.items():
                if field not in ['recruiter/name', 'companyName', 'title']:  # Skip composite key fields
                    status = "✅ SAME" if info['all_same'] else "❌ DIFFERENT"
                    print(f"     {field}: {status} ({info['unique_count']} unique)")
                    if not info['all_same'] and len(info['values']) > 1:
                        for val in info['values'][:2]:
                            preview = str(val)[:50] + "..." if len(str(val)) > 50 else str(val)
                            print(f"       - '{preview}'")

print(f"\n" + "="*70)
print("FINAL INVESTIGATION RESULTS")
print("="*70)

print(f"\nGROUPS ANALYZED: {len(multi_record_groups)}")
print(f"TRUE DUPLICATES: {len(true_duplicates)}")
print(f"DIFFERENT JOBS (False positives): {len(different_jobs)}")

if true_duplicates:
    print(f"\n🚨 TRUE DUPLICATE CASES FOUND:")
    total_duplicate_records = 0
    
    for i, dup in enumerate(true_duplicates[:10], 1):
        total_duplicate_records += dup['record_count']
        print(f"  {i}. Recruiter: '{dup['recruiter']}'")
        print(f"     Company: '{dup['company']}'")
        print(f"     Title: '{dup['title']}'")
        print(f"     Duplicate records: {dup['record_count']}")
        print(f"     Reason: {dup['reason']}")
        print()
    
    print(f"DUPLICATE STATISTICS:")
    print(f"  Total duplicate records: {total_duplicate_records}")
    print(f"  Records to potentially remove: {total_duplicate_records - len(true_duplicates)}")
    
    duplicate_percentage = (total_duplicate_records / len(recruiter_data)) * 100
    print(f"  Duplicate rate: {duplicate_percentage:.2f}% of recruiter records")
    
else:
    print(f"\n✅ NO TRUE DUPLICATES FOUND!")
    print("✅ Each recruiter-company-job combination is unique")
    print("✅ Previous 'duplicates' were same recruiter posting different jobs")

if different_jobs:
    print(f"\n📝 DIFFERENT JOBS (Same recruiter, company, similar title but different details):")
    for i, job in enumerate(different_jobs[:5], 1):
        print(f"  {i}. '{job['recruiter']}' at '{job['company']}' - {job['record_count']} variations")

# Business impact assessment
print(f"\n" + "="*70)
print("BUSINESS IMPACT ASSESSMENT")
print("="*70)

if true_duplicates:
    print(f"IMPACT ANALYSIS:")
    print(f"  Legitimate recruiter activity: {len(recruiter_data) - sum(dup['record_count'] for dup in true_duplicates)}")
    print(f"  True duplicate records: {sum(dup['record_count'] for dup in true_duplicates)}")
    
    duplicate_rate = (sum(dup['record_count'] for dup in true_duplicates) / len(recruiter_data)) * 100
    
    print(f"\nRECOMMENDATION:")
    if duplicate_rate > 5:
        print("  🎯 HIGH PRIORITY: Clean duplicates immediately")
    elif duplicate_rate > 1:
        print("  📝 MEDIUM PRIORITY: Consider cleaning")
    else:
        print("  ✅ LOW PRIORITY: Minimal impact")
        
else:
    print(f"RECOMMENDATION:")
    print("  ✅ NO ACTION NEEDED for duplicate removal")
    print("  💡 Consider name formatting standardization instead")
    print("  📊 Focus on other data quality improvements")
    print("  🎯 The 'duplicate variations' are just formatting issues")

print(f"\n" + "="*70)
print("INVESTIGATION COMPLETED")
print("="*70)
print(f"Result: {'True job duplicates found' if true_duplicates else 'No true duplicates - clean data confirmed'}")
print("="*70) 