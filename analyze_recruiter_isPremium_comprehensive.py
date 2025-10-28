import pandas as pd
import numpy as np
from datetime import datetime

# Phase 72: Comprehensive Analysis of recruiter/isPremium Column
print("=== RECRUITER/ISPREMIUM COMPREHENSIVE ANALYSIS ===")
print(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Phase: 72 - Premium Recruiter Status Analysis")

# Load dataset from Phase 71
df = pd.read_csv('dataset_network_level_transformed.csv')
print(f"\nDATASET OVERVIEW:")
print(f"Source: dataset_network_level_transformed.csv (Phase 71 output)")
print(f"Shape: {df.shape}")
print(f"Memory usage: {df.memory_usage(deep=True).sum()/1024/1024:.2f} MB")

# Target column identification
target_column = 'recruiter/isPremium'
print(f"\n" + "="*70)
print(f"TARGET COLUMN ANALYSIS: {target_column}")
print("="*70)

# 1. COLUMN MEANING AND REPRESENTATION
print(f"\n1. COLUMN MEANING AND REPRESENTATION:")
print("="*50)

if target_column in df.columns:
    print(f"✅ Column exists: {target_column}")
    
    # Basic information
    print(f"\nBasic Information:")
    print(f"  Data type: {df[target_column].dtype}")
    print(f"  Total records: {len(df)}")
    print(f"  Non-null records: {df[target_column].notna().sum()}")
    print(f"  Null records: {df[target_column].isna().sum()}")
    print(f"  Null percentage: {(df[target_column].isna().sum()/len(df)*100):.2f}%")
    
    # Business meaning analysis
    print(f"\nBUSINESS MEANING INTERPRETATION:")
    print(f"📊 LinkedIn Premium Recruiter Status Analysis")
    print(f"🎯 Purpose: Indicates if recruiter has LinkedIn Premium/Recruiter license")
    print(f"💼 Business Context: Premium recruiters have enhanced search, messaging, and analytics capabilities")
    print(f"📈 Strategic Value: Premium status often correlates with:")
    print(f"   - Larger recruiting teams")
    print(f"   - Higher-volume hiring")
    print(f"   - More sophisticated talent acquisition")
    print(f"   - Better candidate engagement tools")
    
    # Value analysis
    print(f"\nVALUE ANALYSIS:")
    unique_values = df[target_column].unique()
    print(f"Unique values: {len(unique_values)}")
    print(f"Unique values list: {sorted([str(v) for v in unique_values if pd.notna(v)])}")
    
    value_counts = df[target_column].value_counts(dropna=False)
    print(f"\nValue distribution:")
    for value, count in value_counts.items():
        percentage = (count / len(df)) * 100
        if pd.isna(value):
            print(f"  NULL: {count:,} records ({percentage:.2f}%)")
        else:
            print(f"  {value}: {count:,} records ({percentage:.2f}%)")
    
else:
    print(f"❌ Column not found: {target_column}")
    print("Available columns with 'premium' or 'Premium':")
    premium_cols = [col for col in df.columns if 'premium' in col.lower()]
    for col in premium_cols:
        print(f"  - {col}")

# 2. DATA CONSISTENCY AND CONFLICTS
print(f"\n2. DATA CONSISTENCY AND CONFLICTS WITH OTHER COLUMNS:")
print("="*50)

if target_column in df.columns:
    # Check for logical consistency
    print("Checking for logical consistency...")
    
    # Analyze relationship with recruiter/name
    if 'recruiter/name' in df.columns:
        print(f"\n📊 Relationship with recruiter/name:")
        cross_tab = pd.crosstab(
            df['recruiter/name'].isna(), 
            df[target_column].isna(), 
            margins=True
        )
        print(cross_tab)
        
        # Check for conflicts (premium status without recruiter name)
        has_premium_no_name = df[target_column].notna() & df['recruiter/name'].isna()
        if has_premium_no_name.any():
            print(f"⚠️ CONFLICT: {has_premium_no_name.sum()} records have premium status but no recruiter name")
        else:
            print("✅ No conflicts: Premium status aligns with recruiter name presence")
    
    # Analyze relationship with recruiter_network_level
    if 'recruiter_network_level' in df.columns:
        print(f"\n📊 Relationship with recruiter_network_level:")
        cross_analysis = pd.crosstab(
            df['recruiter_network_level'], 
            df[target_column], 
            margins=True, 
            dropna=False
        )
        print(cross_analysis)
        
        # Check for suspicious patterns
        network_unknown_with_premium = (df['recruiter_network_level'] == 'Network_Unknown') & df[target_column].notna()
        if network_unknown_with_premium.any():
            print(f"🤔 PATTERN: {network_unknown_with_premium.sum()} records have unknown network but known premium status")
    
    # Data type consistency
    print(f"\nDATA TYPE CONSISTENCY:")
    print(f"Expected type for isPremium: boolean (True/False)")
    print(f"Actual type: {df[target_column].dtype}")
    
    if df[target_column].dtype == 'object':
        string_values = df[target_column].dropna().astype(str).unique()
        print(f"String representations: {sorted(string_values)}")
        
        # Check for boolean-like values
        boolean_like = {'true', 'false', 'True', 'False', '1', '0', 'yes', 'no'}
        actual_values = set(str(v).lower() for v in df[target_column].dropna())
        if actual_values.intersection(boolean_like):
            print("✅ Contains boolean-like values - good for conversion")
        else:
            print("⚠️ Non-standard boolean representation")

# 3. DATA TYPE COMPATIBILITY
print(f"\n3. DATA TYPE COMPATIBILITY:")
print("="*50)

if target_column in df.columns:
    current_dtype = df[target_column].dtype
    print(f"Current data type: {current_dtype}")
    
    # Memory usage
    memory_usage = df[target_column].memory_usage(deep=True) / 1024
    print(f"Current memory usage: {memory_usage:.2f} KB")
    
    # Optimal data type analysis
    print(f"\nOPTIMAL DATA TYPE ANALYSIS:")
    
    if df[target_column].notna().any():
        non_null_values = df[target_column].dropna()
        
        # Check if can be boolean
        unique_non_null = set(str(v).lower() for v in non_null_values)
        boolean_candidates = {'true', 'false', '1', '0', 'yes', 'no'}
        
        if len(unique_non_null) <= 2 and unique_non_null.issubset(boolean_candidates):
            print("✅ RECOMMENDED: boolean dtype")
            print(f"   - Perfect for True/False premium status")
            print(f"   - Memory efficient")
            print(f"   - Semantically correct")
        elif len(unique_non_null) <= 10:
            print("✅ ALTERNATIVE: categorical dtype")
            print(f"   - Good for small number of categories")
            print(f"   - Memory efficient for repeated values")
        else:
            print("📝 Current object dtype may be appropriate")
    
    # Type conversion feasibility
    print(f"\nTYPE CONVERSION FEASIBILITY:")
    try:
        # Test boolean conversion
        non_null_sample = df[target_column].dropna().head(10)
        print(f"Sample values for conversion test: {list(non_null_sample)}")
    except Exception as e:
        print(f"Error accessing sample values: {e}")

# 4. NULL DENSITY ANALYSIS AND FILLING STRATEGIES
print(f"\n4. NULL DENSITY ANALYSIS AND FILLING STRATEGIES:")
print("="*50)

if target_column in df.columns:
    null_count = df[target_column].isna().sum()
    null_percentage = (null_count / len(df)) * 100
    
    print(f"NULL STATISTICS:")
    print(f"  Null count: {null_count:,}")
    print(f"  Null percentage: {null_percentage:.2f}%")
    print(f"  Non-null count: {(len(df) - null_count):,}")
    
    # Null density categorization
    if null_percentage >= 80:
        density_category = "EXTREMELY HIGH"
        action = "Consider column deletion or major data collection effort"
    elif null_percentage >= 60:
        density_category = "VERY HIGH"
        action = "Requires strategic null handling approach"
    elif null_percentage >= 40:
        density_category = "HIGH"
        action = "Null filling strategy needed"
    elif null_percentage >= 20:
        density_category = "MODERATE"
        action = "Standard null handling appropriate"
    elif null_percentage >= 5:
        density_category = "LOW"
        action = "Simple null handling sufficient"
    else:
        density_category = "MINIMAL"
        action = "No special null handling needed"
    
    print(f"\nNULL DENSITY ASSESSMENT:")
    print(f"  Category: {density_category}")
    print(f"  Recommended action: {action}")
    
    # Null pattern analysis
    print(f"\nNULL PATTERN ANALYSIS:")
    
    # Check null patterns with related columns
    if 'recruiter/name' in df.columns:
        both_null = (df[target_column].isna() & df['recruiter/name'].isna()).sum()
        target_null_name_exists = (df[target_column].isna() & df['recruiter/name'].notna()).sum()
        
        print(f"  Both isPremium and name null: {both_null:,} ({(both_null/len(df)*100):.2f}%)")
        print(f"  isPremium null but name exists: {target_null_name_exists:,} ({(target_null_name_exists/len(df)*100):.2f}%)")
        
        if both_null > 0:
            print("  💡 Pattern: Null isPremium strongly correlates with missing recruiter info")
        
        if target_null_name_exists > 0:
            print("  🤔 Pattern: Some recruiters have names but missing premium status")
    
    # Filling strategies
    print(f"\nRECOMMENDED FILLING STRATEGIES:")
    
    if null_percentage > 50:
        print("  🎯 PRIMARY STRATEGY: Business logic-based filling")
        print("     - If no recruiter info → 'Unknown' or separate category")
        print("     - If recruiter exists but no premium info → 'Not_Premium' (conservative assumption)")
        
        print("  🎯 ALTERNATIVE: Create 'Premium_Status_Unknown' category")
        print("     - Maintains data integrity")
        print("     - Preserves uncertainty information")
    else:
        print("  🎯 STRATEGY: Conservative assumption")
        print("     - Unknown premium status → False (Not Premium)")
        print("     - Rationale: Premium status is typically known and promoted")

# 5. FORMAT STANDARDIZATION NEEDS
print(f"\n5. FORMAT STANDARDIZATION NEEDS:")
print("="*50)

if target_column in df.columns and df[target_column].notna().any():
    non_null_values = df[target_column].dropna()
    
    print(f"CURRENT FORMAT ANALYSIS:")
    print(f"  Data type: {df[target_column].dtype}")
    print(f"  Sample values: {list(non_null_values.head(10))}")
    
    # Check for format inconsistencies
    if df[target_column].dtype == 'object':
        value_formats = {}
        for value in non_null_values.unique():
            str_val = str(value)
            if str_val.lower() in ['true', '1', 'yes', 'y']:
                value_formats[value] = 'TRUE_EQUIVALENT'
            elif str_val.lower() in ['false', '0', 'no', 'n']:
                value_formats[value] = 'FALSE_EQUIVALENT'
            else:
                value_formats[value] = 'NON_STANDARD'
        
        print(f"\nFORMAT CATEGORIZATION:")
        for value, category in value_formats.items():
            count = (df[target_column] == value).sum()
            print(f"  '{value}' → {category}: {count:,} records")
        
        # Standardization recommendation
        non_standard = [v for v, cat in value_formats.items() if cat == 'NON_STANDARD']
        if non_standard:
            print(f"\n⚠️ NON-STANDARD VALUES FOUND: {non_standard}")
            print("✅ RECOMMENDATION: Standardize to boolean True/False")
        else:
            print(f"\n✅ STANDARDIZATION ASSESSMENT: Values can be standardized to boolean")
    
    elif df[target_column].dtype in ['bool', 'boolean']:
        print("✅ Already in optimal boolean format")
    
    # Standardization strategy
    print(f"\nSTANDARDIZATION STRATEGY:")
    print("  🎯 TARGET FORMAT: boolean (True/False)")
    print("  📝 MAPPING RULES:")
    print("     - 'true', 'True', '1', 'yes' → True")
    print("     - 'false', 'False', '0', 'no' → False")
    print("     - null → False (conservative) or 'Unknown' category")

# 6. SIMILAR VALUE CONSOLIDATION
print(f"\n6. SIMILAR VALUE CONSOLIDATION:")
print("="*50)

if target_column in df.columns and df[target_column].notna().any():
    print("CONSOLIDATION ANALYSIS:")
    
    value_counts = df[target_column].value_counts()
    print(f"Current unique values: {len(value_counts)}")
    
    # Group similar values
    consolidation_groups = {}
    for value in value_counts.index:
        str_val = str(value).lower()
        if str_val in ['true', '1', 'yes', 'y']:
            consolidation_groups.setdefault('PREMIUM', []).append(value)
        elif str_val in ['false', '0', 'no', 'n']:
            consolidation_groups.setdefault('NOT_PREMIUM', []).append(value)
        else:
            consolidation_groups.setdefault('OTHER', []).append(value)
    
    print(f"\nCONSOLIDATION GROUPS:")
    total_consolidatable = 0
    for group, values in consolidation_groups.items():
        group_count = sum(value_counts[v] for v in values)
        print(f"  {group}: {values} → {group_count:,} records")
        if len(values) > 1:
            total_consolidatable += group_count
    
    if total_consolidatable > 0:
        print(f"\n✅ CONSOLIDATION OPPORTUNITY: {total_consolidatable:,} records can be standardized")
        print("🎯 RECOMMENDED ACTION: Convert all to boolean True/False")
    else:
        print(f"\n📝 No consolidation needed - values already consistent")

# 7. MULTIPLE COLUMN ANALYSIS
print(f"\n7. MULTIPLE COLUMN ANALYSIS:")
print("="*50)

print("RECRUITER-RELATED COLUMNS INTERACTION:")

recruiter_columns = [col for col in df.columns if 'recruiter' in col.lower()]
print(f"Found recruiter columns: {recruiter_columns}")

if len(recruiter_columns) > 1:
    print(f"\nCORRELATION ANALYSIS:")
    
    # Create correlation matrix for recruiter columns
    recruiter_data = df[recruiter_columns].copy()
    
    # Convert to numeric for correlation where possible
    numeric_recruiter_data = pd.DataFrame()
    for col in recruiter_columns:
        if col == target_column:
            # Convert isPremium to numeric
            if df[col].dtype == 'object':
                converted = df[col].map({'true': 1, 'True': 1, 'false': 0, 'False': 0, '1': 1, '0': 0})
                numeric_recruiter_data[col] = converted
            else:
                numeric_recruiter_data[col] = pd.to_numeric(df[col], errors='coerce')
        elif df[col].dtype in ['object', 'category']:
            # Convert categorical to numeric
            numeric_recruiter_data[col] = pd.factorize(df[col])[0]
        else:
            numeric_recruiter_data[col] = df[col]
    
    # Calculate correlations
    correlations = numeric_recruiter_data.corr()
    if target_column in correlations.columns:
        target_correlations = correlations[target_column].abs().sort_values(ascending=False)
        print(f"\nCorrelations with {target_column}:")
        for col, corr in target_correlations.items():
            if col != target_column and not pd.isna(corr):
                print(f"  {col}: {corr:.3f}")

# 8. SIMILARITY WITH OTHER COLUMNS
print(f"\n8. SIMILARITY WITH OTHER COLUMNS:")
print("="*50)

if target_column in df.columns:
    print("SEARCHING FOR SIMILAR COLUMNS...")
    
    # Look for columns with similar null patterns
    target_null_pattern = df[target_column].isna()
    
    similar_columns = []
    for col in df.columns:
        if col != target_column:
            # Check null pattern similarity
            col_null_pattern = df[col].isna()
            similarity = (target_null_pattern == col_null_pattern).mean()
            
            if similarity > 0.95:  # 95% similar null patterns
                similar_columns.append((col, similarity))
    
    if similar_columns:
        print(f"\nCOLUMNS WITH SIMILAR NULL PATTERNS:")
        for col, similarity in sorted(similar_columns, key=lambda x: x[1], reverse=True):
            print(f"  {col}: {similarity:.3f} similarity")
            
        print(f"\n🤔 INVESTIGATION NEEDED:")
        print("   These columns have very similar null patterns.")
        print("   Could indicate:")
        print("   - Data collection from same source")
        print("   - Related business logic")
        print("   - Potential redundancy")
    else:
        print("✅ No columns with highly similar null patterns found")
    
    # Look for potential duplicates or alternatives
    print(f"\nPOTENTIAL DUPLICATE/ALTERNATIVE COLUMNS:")
    premium_related = [col for col in df.columns if 'premium' in col.lower() and col != target_column]
    subscription_related = [col for col in df.columns if any(word in col.lower() for word in ['subscription', 'paid', 'plan', 'account'])]
    
    candidates = premium_related + subscription_related
    if candidates:
        print(f"  Potential alternatives: {candidates}")
        for col in candidates[:3]:  # Check first 3
            if col in df.columns:
                print(f"  {col}: {df[col].dtype}, {df[col].notna().sum()} non-null values")
    else:
        print("  No obvious alternative columns found")

# 9. ADDITIONAL INSIGHTS AND BUSINESS VALUE
print(f"\n9. ADDITIONAL INSIGHTS AND BUSINESS VALUE:")
print("="*50)

if target_column in df.columns:
    print("BUSINESS VALUE ASSESSMENT:")
    
    # Calculate business metrics
    total_records = len(df)
    non_null_records = df[target_column].notna().sum()
    
    if non_null_records > 0:
        # Assuming True values indicate premium
        if df[target_column].dtype == 'object':
            premium_count = sum(str(val).lower() in ['true', '1', 'yes'] for val in df[target_column].dropna())
        else:
            premium_count = df[target_column].sum() if df[target_column].dtype == 'bool' else 0
        
        premium_rate = (premium_count / non_null_records) * 100 if non_null_records > 0 else 0
        
        print(f"\nKEY BUSINESS METRICS:")
        print(f"  Premium recruiter rate: {premium_rate:.2f}% of known recruiters")
        print(f"  Premium recruiters: {premium_count:,} out of {non_null_records:,}")
        print(f"  Data coverage: {(non_null_records/total_records*100):.2f}% of total jobs")
        
        # Business insights
        print(f"\nBUSINESS INSIGHTS:")
        print(f"  💼 Premium Recruiter Prevalence: {premium_rate:.1f}%")
        if premium_rate > 50:
            print("     → High premium adoption suggests professional recruiting market")
        elif premium_rate > 20:
            print("     → Moderate premium adoption, mixed recruiting approaches")
        else:
            print("     → Low premium adoption, more individual/small company recruiting")
        
        print(f"  📊 Data Quality Impact:")
        data_coverage = (non_null_records/total_records*100)
        if data_coverage > 80:
            print(f"     → Excellent coverage ({data_coverage:.1f}%) - reliable for analysis")
        elif data_coverage > 50:
            print(f"     → Good coverage ({data_coverage:.1f}%) - usable with caution")
        else:
            print(f"     → Poor coverage ({data_coverage:.1f}%) - limited analytical value")
    
    print(f"\nSTRATEGIC VALUE FOR ANALYSIS:")
    print("  🎯 POTENTIAL USE CASES:")
    print("     - Recruiter quality assessment")
    print("     - Job posting quality correlation")
    print("     - Response rate prediction")
    print("     - Employer branding analysis")
    print("     - Market segmentation (premium vs non-premium)")
    
    print(f"\n  📈 ANALYTICAL OPPORTUNITIES:")
    print("     - Premium status vs job requirements sophistication")
    print("     - Premium status vs salary ranges")
    print("     - Premium status vs company size")
    print("     - Premium status vs hiring success rates")
    
    # Final recommendation
    null_percentage = (df[target_column].isna().sum() / len(df)) * 100
    
    print(f"\nFINAL BUSINESS VALUE ASSESSMENT:")
    if null_percentage < 20 and non_null_records > 1000:
        business_value = "HIGH"
        recommendation = "OPTIMIZE and use for analysis"
    elif null_percentage < 50 and non_null_records > 500:
        business_value = "MEDIUM"
        recommendation = "CLEAN and use selectively"
    elif null_percentage < 80:
        business_value = "LOW"
        recommendation = "FILL NULLS or use with extreme caution"
    else:
        business_value = "MINIMAL"
        recommendation = "CONSIDER DELETION due to poor data quality"
    
    print(f"  Business Value: {business_value}")
    print(f"  Recommendation: {recommendation}")

print(f"\n" + "="*70)
print("COMPREHENSIVE ANALYSIS COMPLETED")
print("="*70)
print(f"Column: {target_column}")
print(f"Analysis completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("Ready for decision on optimization strategy")
print("="*70) 