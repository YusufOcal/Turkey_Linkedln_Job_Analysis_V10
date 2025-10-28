import pandas as pd
import numpy as np
from collections import Counter
import re

def analyze_recruiter_primaryInsight():
    """
    Comprehensive analysis of recruiter/primaryInsight column following specific criteria:
    1. Column meaning and representation
    2. Data consistency and cross-column comparison
    3. Data type compatibility
    4. Null density analysis
    5. Format standardization opportunities
    6. Multiple column analysis
    7. Similarity analysis with other columns
    8. Additional insights and recommendations
    """
    
    print("=" * 80)
    print("PHASE 74: RECRUITER/PRIMARYINSIGHT COMPREHENSIVE ANALYSIS")
    print("=" * 80)
    
    # Load the enhanced dataset
    df = pd.read_csv('dataset_recruiter_enhanced.csv')
    
    print(f"\n📊 DATASET OVERVIEW:")
    print(f"Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
    print(f"Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    
    # Check if recruiter/primaryInsight column exists
    target_col = 'recruiter/primaryInsight'
    if target_col not in df.columns:
        print(f"\n❌ ERROR: Column '{target_col}' not found!")
        print("Available recruiter columns:")
        recruiter_cols = [col for col in df.columns if 'recruiter' in col.lower()]
        for col in recruiter_cols:
            print(f"  - {col}")
        return
    
    print(f"\n🎯 TARGET COLUMN: {target_col}")
    print("=" * 50)
    
    # 1. COLUMN MEANING AND REPRESENTATION
    print("\n1️⃣ COLUMN MEANING & REPRESENTATION:")
    print("-" * 40)
    
    col_data = df[target_col]
    print(f"Data Type: {col_data.dtype}")
    print(f"Total Records: {len(col_data):,}")
    print(f"Non-null Records: {col_data.notna().sum():,} ({col_data.notna().sum()/len(col_data)*100:.2f}%)")
    print(f"Null Records: {col_data.isna().sum():,} ({col_data.isna().sum()/len(col_data)*100:.2f}%)")
    
    # Sample values for understanding
    non_null_values = col_data.dropna()
    if len(non_null_values) > 0:
        print(f"\nUnique Values: {non_null_values.nunique():,}")
        print(f"Sample Values (first 10):")
        for i, value in enumerate(non_null_values.head(10).unique()):
            print(f"  {i+1:2d}. '{value}'")
        
        # Value length analysis
        value_lengths = non_null_values.astype(str).str.len()
        print(f"\nValue Length Statistics:")
        print(f"  Min Length: {value_lengths.min()}")
        print(f"  Max Length: {value_lengths.max()}")
        print(f"  Mean Length: {value_lengths.mean():.1f}")
        print(f"  Median Length: {value_lengths.median():.1f}")
    
    # 2. DATA CONSISTENCY AND CROSS-COLUMN COMPARISON
    print("\n2️⃣ DATA CONSISTENCY & CROSS-COLUMN COMPARISON:")
    print("-" * 50)
    
    # Check recruiter-related columns for consistency
    recruiter_cols = [col for col in df.columns if 'recruiter' in col.lower()]
    print(f"Related Recruiter Columns ({len(recruiter_cols)}):")
    for col in recruiter_cols:
        null_count = df[col].isna().sum()
        null_pct = null_count / len(df) * 100
        print(f"  - {col}: {null_count:,} nulls ({null_pct:.1f}%)")
    
    # Cross-comparison: when recruiter/name exists, does primaryInsight exist?
    if 'recruiter/name' in df.columns:
        name_exists = df['recruiter/name'].notna()
        insight_exists = df[target_col].notna()
        
        print(f"\nCross-Column Consistency Analysis:")
        print(f"Records with recruiter/name: {name_exists.sum():,}")
        print(f"Records with primaryInsight: {insight_exists.sum():,}")
        
        # When name exists, how often does insight exist?
        both_exist = name_exists & insight_exists
        name_only = name_exists & ~insight_exists
        insight_only = ~name_exists & insight_exists
        neither = ~name_exists & ~insight_exists
        
        print(f"Both name and insight: {both_exist.sum():,} ({both_exist.sum()/len(df)*100:.1f}%)")
        print(f"Name only (no insight): {name_only.sum():,} ({name_only.sum()/len(df)*100:.1f}%)")
        print(f"Insight only (no name): {insight_only.sum():,} ({insight_only.sum()/len(df)*100:.1f}%)")
        print(f"Neither: {neither.sum():,} ({neither.sum()/len(df)*100:.1f}%)")
    
    # 3. DATA TYPE COMPATIBILITY
    print("\n3️⃣ DATA TYPE COMPATIBILITY:")
    print("-" * 35)
    
    print(f"Current Data Type: {col_data.dtype}")
    
    # Check if all non-null values are strings
    non_null_sample = col_data.dropna().head(100)
    all_strings = all(isinstance(val, str) for val in non_null_sample)
    print(f"All non-null values are strings: {all_strings}")
    
    # Check for numeric patterns
    if len(non_null_values) > 0:
        # Test if values could be numeric
        numeric_pattern = non_null_values.astype(str).str.match(r'^-?\d+\.?\d*$')
        numeric_count = numeric_pattern.sum()
        print(f"Values matching numeric pattern: {numeric_count} ({numeric_count/len(non_null_values)*100:.1f}%)")
        
        # Test if values could be boolean
        boolean_values = non_null_values.astype(str).str.lower().isin(['true', 'false', '1', '0', 'yes', 'no'])
        boolean_count = boolean_values.sum()
        print(f"Values matching boolean pattern: {boolean_count} ({boolean_count/len(non_null_values)*100:.1f}%)")
        
        # Recommended data type
        if numeric_count > len(non_null_values) * 0.8:
            print("🔧 RECOMMENDATION: Consider converting to numeric type")
        elif boolean_count > len(non_null_values) * 0.8:
            print("🔧 RECOMMENDATION: Consider converting to boolean type")
        else:
            print("✅ RECOMMENDATION: Keep as object/string type")
    
    # 4. NULL DENSITY ANALYSIS
    print("\n4️⃣ NULL DENSITY ANALYSIS:")
    print("-" * 30)
    
    null_percentage = col_data.isna().sum() / len(col_data) * 100
    print(f"Null Percentage: {null_percentage:.2f}%")
    
    if null_percentage > 70:
        print("⚠️  HIGH NULL DENSITY: Consider column elimination or major data acquisition")
    elif null_percentage > 40:
        print("⚠️  MODERATE NULL DENSITY: Investigate filling strategies")
    else:
        print("✅ ACCEPTABLE NULL DENSITY: Standard filling approaches applicable")
    
    # Null filling recommendations
    print(f"\nNull Filling Recommendations:")
    if len(non_null_values) > 0:
        # Check if there's a pattern in non-null values
        value_counts = non_null_values.value_counts()
        most_common = value_counts.head(3)
        
        print(f"Most common values:")
        for value, count in most_common.items():
            pct = count / len(non_null_values) * 100
            print(f"  '{value}': {count:,} ({pct:.1f}%)")
        
        if len(value_counts) == 1:
            print("🔧 RECOMMENDATION: Single unique value - consider boolean conversion or column elimination")
        elif most_common.iloc[0] / len(non_null_values) > 0.8:
            print(f"🔧 RECOMMENDATION: Fill nulls with most common value: '{most_common.index[0]}'")
        else:
            print("🔧 RECOMMENDATION: Use context-based filling or 'Unknown' category")
    
    # 5. FORMAT STANDARDIZATION
    print("\n5️⃣ FORMAT STANDARDIZATION:")
    print("-" * 32)
    
    if len(non_null_values) > 0:
        # Case analysis
        has_mixed_case = False
        case_variations = {}
        
        for value in non_null_values.unique():
            str_value = str(value)
            lower_version = str_value.lower()
            if lower_version in case_variations:
                case_variations[lower_version].append(str_value)
                has_mixed_case = True
            else:
                case_variations[lower_version] = [str_value]
        
        mixed_case_count = sum(1 for variations in case_variations.values() if len(variations) > 1)
        
        print(f"Values with case variations: {mixed_case_count}")
        if mixed_case_count > 0:
            print("Sample case variations:")
            count = 0
            for lower, variations in case_variations.items():
                if len(variations) > 1 and count < 5:
                    print(f"  '{lower}' -> {variations}")
                    count += 1
        
        # Whitespace analysis
        has_whitespace_issues = non_null_values.astype(str).str.contains(r'^\s+|\s+$|\s{2,}').any()
        print(f"Values with whitespace issues: {has_whitespace_issues}")
        
        if has_whitespace_issues:
            whitespace_count = non_null_values.astype(str).str.contains(r'^\s+|\s+$|\s{2,}').sum()
            print(f"  Count: {whitespace_count} ({whitespace_count/len(non_null_values)*100:.1f}%)")
        
        # Turkish character analysis
        turkish_chars = non_null_values.astype(str).str.contains(r'[çğıöşüÇĞIÖŞÜ]').any()
        print(f"Contains Turkish characters: {turkish_chars}")
        
        if turkish_chars:
            turkish_count = non_null_values.astype(str).str.contains(r'[çğıöşüÇĞIÖŞÜ]').sum()
            print(f"  Count: {turkish_count} ({turkish_count/len(non_null_values)*100:.1f}%)")
    
    # 6. MULTIPLE COLUMN ANALYSIS
    print("\n6️⃣ MULTIPLE COLUMN ANALYSIS:")
    print("-" * 32)
    
    # Check if this is part of a nested structure
    similar_pattern_cols = [col for col in df.columns if col.startswith('recruiter/') and 'insight' in col.lower()]
    print(f"Columns with 'insight' pattern: {len(similar_pattern_cols)}")
    for col in similar_pattern_cols:
        print(f"  - {col}")
    
    # Check for potential splitting opportunities
    if len(non_null_values) > 0:
        # Look for delimiter patterns
        delimiters = [',', ';', '|', ':', '-', ' - ', ' / ']
        delimiter_found = False
        
        for delimiter in delimiters:
            has_delimiter = non_null_values.astype(str).str.contains(re.escape(delimiter)).any()
            if has_delimiter:
                delimiter_count = non_null_values.astype(str).str.contains(re.escape(delimiter)).sum()
                print(f"Values with '{delimiter}': {delimiter_count} ({delimiter_count/len(non_null_values)*100:.1f}%)")
                delimiter_found = True
        
        if not delimiter_found:
            print("No common delimiters found - single value column")
    
    # 7. SIMILARITY ANALYSIS WITH OTHER COLUMNS
    print("\n7️⃣ SIMILARITY ANALYSIS:")
    print("-" * 28)
    
    # Compare with other recruiter columns
    similar_columns = []
    
    for col in recruiter_cols:
        if col != target_col and col in df.columns:
            # Compare null patterns
            col_nulls = df[col].isna()
            target_nulls = df[target_col].isna()
            
            null_similarity = (col_nulls == target_nulls).sum() / len(df) * 100
            print(f"Null pattern similarity with '{col}': {null_similarity:.1f}%")
            
            # If both have non-null values, compare content
            both_non_null = df[col].notna() & df[target_col].notna()
            if both_non_null.sum() > 0:
                # Simple string comparison for small samples
                if both_non_null.sum() < 1000:
                    content_match = (df.loc[both_non_null, col].astype(str) == 
                                   df.loc[both_non_null, target_col].astype(str)).sum()
                    content_similarity = content_match / both_non_null.sum() * 100
                    print(f"Content similarity with '{col}': {content_similarity:.1f}%")
                    
                    if content_similarity > 80:
                        similar_columns.append((col, content_similarity))
    
    if similar_columns:
        print(f"\n⚠️  HIGHLY SIMILAR COLUMNS DETECTED:")
        for col, similarity in similar_columns:
            print(f"  - {col}: {similarity:.1f}% similarity")
        print("🔧 RECOMMENDATION: Consider merging or eliminating redundant columns")
    
    # 8. BUSINESS INSIGHTS & RECOMMENDATIONS
    print("\n8️⃣ BUSINESS INSIGHTS & RECOMMENDATIONS:")
    print("-" * 45)
    
    if len(non_null_values) > 0:
        value_counts = non_null_values.value_counts()
        unique_count = len(value_counts)
        
        print(f"Value Distribution Analysis:")
        print(f"  Total unique values: {unique_count:,}")
        print(f"  Most frequent value: '{value_counts.index[0]}' ({value_counts.iloc[0]:,} times)")
        print(f"  Value concentration: {value_counts.iloc[0]/len(non_null_values)*100:.1f}%")
        
        # Business value assessment
        if unique_count == 1:
            print("\n🔴 ZERO BUSINESS VALUE: Single unique value - no analytical insights possible")
            print("🔧 RECOMMENDATION: Delete column to optimize dataset")
        elif unique_count < 5:
            print(f"\n🟡 LIMITED BUSINESS VALUE: Only {unique_count} categories")
            print("🔧 RECOMMENDATION: Consider boolean conversion or categorical optimization")
        elif unique_count < 20:
            print(f"\n🟢 MODERATE BUSINESS VALUE: {unique_count} categories suitable for analysis")
            print("🔧 RECOMMENDATION: Optimize as categorical data for segmentation")
        else:
            print(f"\n🟢 HIGH BUSINESS VALUE: {unique_count} values provide rich analytical possibilities")
            print("🔧 RECOMMENDATION: Maintain as-is for detailed analytics")
        
        # Specific insight opportunities
        print(f"\nPotential Insight Applications:")
        print(f"  - Recruiter insight categorization and analysis")
        print(f"  - Cross-correlation with job success metrics")
        print(f"  - Recruiter behavior pattern identification")
        print(f"  - Market intelligence and competitive analysis")
    
    # SUMMARY AND FINAL RECOMMENDATIONS
    print("\n" + "=" * 80)
    print("📋 EXECUTIVE SUMMARY & RECOMMENDATIONS")
    print("=" * 80)
    
    print(f"\nColumn: {target_col}")
    print(f"Status: {col_data.notna().sum():,} records ({col_data.notna().sum()/len(col_data)*100:.1f}% filled)")
    print(f"Data Quality: {'✅ Good' if null_percentage < 40 else '⚠️ Needs Attention' if null_percentage < 70 else '❌ Poor'}")
    
    if len(non_null_values) > 0:
        business_value = "High" if len(non_null_values.unique()) > 20 else "Moderate" if len(non_null_values.unique()) > 5 else "Low" if len(non_null_values.unique()) > 1 else "Zero"
        print(f"Business Value: {business_value}")
    
    print(f"\nFinal Recommendations:")
    if null_percentage > 70:
        print("1. Consider column elimination due to high null density")
    else:
        print("1. Implement null filling strategy based on context")
    
    if has_mixed_case:
        print("2. Standardize case formatting (recommend lowercase)")
    
    if len(non_null_values) > 0 and len(non_null_values.unique()) == 1:
        print("3. DELETE COLUMN - Zero variance provides no analytical value")
    elif len(non_null_values) > 0 and len(non_null_values.unique()) < 10:
        print("3. Convert to categorical data type for optimization")
    
    print("4. Cross-reference with recruiter/name for consistency validation")
    print("5. Explore correlation with job posting success metrics")

if __name__ == "__main__":
    analyze_recruiter_primaryInsight() 