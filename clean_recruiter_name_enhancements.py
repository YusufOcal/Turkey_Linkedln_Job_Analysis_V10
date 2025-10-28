import pandas as pd
import numpy as np
import re
from datetime import datetime

# Phase 73: Recruiter Name Enhancement - Limited Scope
print("=== RECRUITER NAME ENHANCEMENT - PHASE 73 ===")
print(f"Operation Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("Scope: Whitespace cleaning + Academic degrees + Activity classification")

# Load dataset from Phase 72
df = pd.read_csv('dataset_isPremium_deleted.csv')
print(f"\nINPUT DATASET INFO:")
print(f"Source: dataset_isPremium_deleted.csv (Phase 72 output)")
print(f"Shape: {df.shape}")
print(f"Memory usage: {df.memory_usage(deep=True).sum()/1024/1024:.2f} MB")

# Focus on recruiter/name column
target_column = 'recruiter/name'
print(f"\nTARGET COLUMN: {target_column}")
print(f"Non-null records: {df[target_column].notna().sum()}")
print(f"Null records: {df[target_column].isna().sum()}")

print(f"\n" + "="*70)
print("OPERATION 1: WHITESPACE CLEANING")
print("="*70)

# Before cleaning analysis
if df[target_column].notna().any():
    before_cleaning = df[target_column].dropna()
    
    print(f"Before cleaning analysis:")
    print(f"  Records with \\xa0: {before_cleaning.str.contains(r'\\xa0', na=False).sum()}")
    print(f"  Records with leading/trailing spaces: {(before_cleaning != before_cleaning.str.strip()).sum()}")
    print(f"  Records with double spaces: {before_cleaning.str.contains(r'  ', na=False).sum()}")
    
    # Sample problematic names
    print(f"\nSample problematic names:")
    problematic = before_cleaning[before_cleaning.str.contains(r'\\xa0|  |^\\s|\\s$', na=False)].head(5)
    for i, name in enumerate(problematic, 1):
        print(f"  {i}. '{repr(name)}'")

# Clean whitespace function
def clean_whitespace(name):
    """Clean all whitespace issues"""
    if pd.isna(name):
        return name
    
    # Convert to string
    cleaned = str(name)
    
    # Remove non-breaking spaces (\xa0)
    cleaned = cleaned.replace('\xa0', ' ')
    
    # Remove leading/trailing whitespace
    cleaned = cleaned.strip()
    
    # Replace multiple spaces with single space
    cleaned = re.sub(r'\s+', ' ', cleaned)
    
    return cleaned

# Apply whitespace cleaning
print(f"\nApplying whitespace cleaning...")
df['recruiter/name'] = df[target_column].apply(clean_whitespace)

# After cleaning analysis
if df[target_column].notna().any():
    after_cleaning = df[target_column].dropna()
    
    print(f"\nAfter cleaning verification:")
    print(f"  Records with \\xa0: {after_cleaning.str.contains(r'\\xa0', na=False).sum()}")
    print(f"  Records with leading/trailing spaces: {(after_cleaning != after_cleaning.str.strip()).sum()}")
    print(f"  Records with double spaces: {after_cleaning.str.contains(r'  ', na=False).sum()}")
    
    # Check unique count improvement
    before_unique = before_cleaning.nunique()
    after_unique = after_cleaning.nunique()
    improvement = before_unique - after_unique
    
    print(f"\nData quality improvement:")
    print(f"  Unique names before: {before_unique}")
    print(f"  Unique names after: {after_unique}")
    print(f"  Duplicates eliminated: {improvement}")
    
    print("✅ Whitespace cleaning completed")

print(f"\n" + "="*70)
print("OPERATION 2: ACADEMIC DEGREE DETECTION")
print("="*70)

# Academic degree patterns
degree_patterns = {
    'recruiterHasMasterDegree': [
        r'\bMA\b', r'\bM\.A\.\b', r'\bM\.A\b',
        r'\bMS\b', r'\bM\.S\.\b', r'\bM\.S\b', 
        r'\bM\.Sc\.\b', r'\bM\.Sc\b', r'\bMSc\b',
        r'\bMaster\b', r'\bMasters\b',
        r'\bM\.Eng\.\b', r'\bM\.Eng\b',
        r'\bMBA\b', r'\bM\.B\.A\.\b',
        r'\bHRM\b.*\bMA\b', r'\bMA.*HRM\b'
    ],
    'recruiterHasPhD': [
        r'\bPhD\b', r'\bPh\.D\.\b', r'\bPh\.D\b',
        r'\bDr\.\b', r'\bDoctor\b', r'\bDoctorate\b'
    ],
    'recruiterHasMBA': [
        r'\bMBA\b', r'\bM\.B\.A\.\b', r'\bM\.B\.A\b'
    ],
    'recruiterHasBachelor': [
        r'\bBA\b', r'\bB\.A\.\b', r'\bB\.A\b',
        r'\bBS\b', r'\bB\.S\.\b', r'\bB\.S\b',
        r'\bB\.Sc\.\b', r'\bB\.Sc\b', r'\bBSc\b',
        r'\bBachelor\b', r'\bBachelors\b'
    ]
}

print(f"Academic degree patterns defined:")
for degree_type, patterns in degree_patterns.items():
    print(f"  {degree_type}: {len(patterns)} patterns")

# Apply degree detection
degree_results = {}

for degree_type, patterns in degree_patterns.items():
    print(f"\nDetecting {degree_type}...")
    
    # Combine all patterns for this degree type
    combined_pattern = '|'.join(patterns)
    
    # Apply detection (case insensitive)
    df[degree_type] = df[target_column].str.contains(
        combined_pattern, 
        case=False, 
        na=False, 
        regex=True
    )
    
    # Count detections
    detection_count = df[degree_type].sum()
    total_recruiters = df[target_column].notna().sum()
    percentage = (detection_count / total_recruiters * 100) if total_recruiters > 0 else 0
    
    print(f"  ✅ {detection_count} recruiters detected ({percentage:.1f}%)")
    
    degree_results[degree_type] = {
        'count': detection_count,
        'percentage': percentage
    }
    
    # Show examples
    if detection_count > 0:
        examples = df[df[degree_type] & df[target_column].notna()][target_column].head(3)
        print(f"  Examples:")
        for i, example in enumerate(examples, 1):
            print(f"    {i}. '{example}'")

print(f"\nAcademic degree detection summary:")
for degree_type, results in degree_results.items():
    print(f"  {degree_type}: {results['count']} ({results['percentage']:.1f}%)")

print("✅ Academic degree detection completed")

print(f"\n" + "="*70)
print("OPERATION 3: RECRUITER ACTIVITY CLASSIFICATION")
print("="*70)

# Calculate recruiter activity levels
print(f"Calculating recruiter activity levels...")

# Count jobs per recruiter
recruiter_activity = df[df[target_column].notna()][target_column].value_counts()

print(f"Recruiter activity statistics:")
print(f"  Total unique recruiters: {len(recruiter_activity)}")
print(f"  Min jobs per recruiter: {recruiter_activity.min()}")
print(f"  Max jobs per recruiter: {recruiter_activity.max()}")
print(f"  Median jobs per recruiter: {recruiter_activity.median()}")
print(f"  Mean jobs per recruiter: {recruiter_activity.mean():.1f}")

# Define activity level thresholds
thresholds = {
    'Single_Job': 1,
    'Low_Activity': (2, 3),
    'Medium_Activity': (4, 10),
    'High_Activity': (11, 25),
    'Power_Recruiter': 26  # 26+
}

print(f"\nActivity level definitions:")
for level, threshold in thresholds.items():
    if isinstance(threshold, tuple):
        print(f"  {level}: {threshold[0]}-{threshold[1]} jobs")
    else:
        if level == 'Single_Job':
            print(f"  {level}: {threshold} job")
        else:
            print(f"  {level}: {threshold}+ jobs")

# Create activity classification function
def classify_recruiter_activity(recruiter_name):
    """Classify recruiter based on job posting activity"""
    if pd.isna(recruiter_name):
        return 'Unknown'
    
    # Get job count for this recruiter
    job_count = recruiter_activity.get(recruiter_name, 0)
    
    if job_count == 1:
        return 'Single_Job'
    elif 2 <= job_count <= 3:
        return 'Low_Activity'
    elif 4 <= job_count <= 10:
        return 'Medium_Activity'
    elif 11 <= job_count <= 25:
        return 'High_Activity'
    elif job_count >= 26:
        return 'Power_Recruiter'
    else:
        return 'Unknown'

# Apply activity classification
print(f"\nApplying activity classification...")
df['recruiterActivityLevel'] = df[target_column].apply(classify_recruiter_activity)

# Analyze activity distribution
activity_distribution = df['recruiterActivityLevel'].value_counts()
print(f"\nActivity level distribution:")
for level, count in activity_distribution.items():
    percentage = (count / len(df)) * 100
    print(f"  {level}: {count:,} records ({percentage:.1f}%)")

# Show examples for each activity level
print(f"\nActivity level examples:")
for level in ['Single_Job', 'Low_Activity', 'Medium_Activity', 'High_Activity', 'Power_Recruiter']:
    examples = df[df['recruiterActivityLevel'] == level][target_column].dropna().unique()[:2]
    if len(examples) > 0:
        job_counts = [recruiter_activity.get(name, 0) for name in examples]
        print(f"  {level}:")
        for name, count in zip(examples, job_counts):
            print(f"    '{name}' ({count} jobs)")

# Convert to categorical for memory efficiency
print(f"\nOptimizing activity level column...")
category_order = ['Single_Job', 'Low_Activity', 'Medium_Activity', 'High_Activity', 'Power_Recruiter', 'Unknown']
df['recruiterActivityLevel'] = pd.Categorical(
    df['recruiterActivityLevel'], 
    categories=category_order, 
    ordered=True
)

print("✅ Recruiter activity classification completed")

# Save enhanced dataset
output_filename = 'dataset_recruiter_enhanced.csv'
df.to_csv(output_filename, index=False)

print(f"\n" + "="*70)
print("FINAL SUMMARY")
print("="*70)

print(f"OUTPUT DATASET SAVED:")
print(f"  Filename: {output_filename}")
print(f"  Shape: {df.shape}")
print(f"  Memory: {df.memory_usage(deep=True).sum()/1024/1024:.2f} MB")

# Summary of new columns created
new_columns = [
    'recruiterHasMasterDegree', 'recruiterHasPhD', 'recruiterHasMBA', 
    'recruiterHasBachelor', 'recruiterActivityLevel'
]

print(f"\nNEW COLUMNS CREATED: {len(new_columns)}")
for col in new_columns:
    if col in df.columns:
        if df[col].dtype == 'bool':
            true_count = df[col].sum()
            print(f"  {col}: {true_count} True values")
        else:
            value_counts = df[col].value_counts()
            print(f"  {col}: {len(value_counts)} categories")

print(f"\nORIGINAL COLUMN STATUS:")
print(f"  recruiter/name: Cleaned, preserved, enhanced")

print(f"\nOPERATIONS COMPLETED:")
print("  ✅ Whitespace cleaning (\\xa0, spaces, trimming)")
print("  ✅ Academic degree detection (4 boolean columns)")
print("  ✅ Recruiter activity classification (categorical)")

# Final verification
print(f"\nFINAL VERIFICATION:")
verification_df = pd.read_csv(output_filename)
print(f"  Re-loaded dataset shape: {verification_df.shape}")
print(f"  All new columns present: {all(col in verification_df.columns for col in new_columns)}")

print(f"\n" + "="*70)
print("PHASE 73 COMPLETED SUCCESSFULLY")
print("="*70)
print(f"Enhanced recruiter data with 5 new intelligence columns")
print(f"Next dataset: {output_filename}")
print(f"Ready for: Phase 74 operations")
print("="*70) 