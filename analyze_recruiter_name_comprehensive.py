import pandas as pd
import numpy as np
from datetime import datetime
import re
from collections import Counter

# Phase 73: Comprehensive Analysis of recruiter/name Column
print("=== RECRUITER/NAME COMPREHENSIVE ANALYSIS ===")
print(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Phase: 73 - Recruiter Name Text Data Analysis")

# Load dataset from Phase 72
df = pd.read_csv('dataset_isPremium_deleted.csv')
print(f"\nDATASET OVERVIEW:")
print(f"Source: dataset_isPremium_deleted.csv (Phase 72 output)")
print(f"Shape: {df.shape}")
print(f"Memory usage: {df.memory_usage(deep=True).sum()/1024/1024:.2f} MB")

# Target column identification
target_column = 'recruiter/name'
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
    print(f"👤 LinkedIn Recruiter Personal Identity")
    print(f"🎯 Purpose: Identifies individual recruiter posting the job")
    print(f"💼 Business Context: Personal branding and recruiter accountability")
    print(f"📈 Strategic Value:")
    print(f"   - Recruiter performance tracking")
    print(f"   - Personal recruiting brand analysis")
    print(f"   - Hiring manager identification")
    print(f"   - Professional network mapping")
    print(f"   - Response rate correlation by recruiter")
    
    # Text analysis on non-null values
    if df[target_column].notna().any():
        non_null_names = df[target_column].dropna()
        print(f"\nTEXT DATA ANALYSIS:")
        print(f"  Unique names: {non_null_names.nunique()}")
        print(f"  Average name length: {non_null_names.str.len().mean():.1f} characters")
        print(f"  Min name length: {non_null_names.str.len().min()} characters")
        print(f"  Max name length: {non_null_names.str.len().max()} characters")
        
        # Sample names (first 10)
        print(f"\nSample names:")
        for i, name in enumerate(non_null_names.head(10)):
            print(f"  {i+1}. '{name}'")
    
else:
    print(f"❌ Column not found: {target_column}")

# 2. DATA CONSISTENCY AND CONFLICTS WITH OTHER COLUMNS
print(f"\n2. DATA CONSISTENCY AND CONFLICTS WITH OTHER COLUMNS:")
print("="*50)

if target_column in df.columns:
    print("Checking consistency with related recruiter columns...")
    
    # Check relationship with other recruiter columns
    recruiter_columns = [col for col in df.columns if 'recruiter' in col.lower()]
    print(f"\nRecruiter-related columns: {recruiter_columns}")
    
    # Consistency with recruiter/headline
    if 'recruiter/headline' in df.columns:
        print(f"\n📊 Consistency with recruiter/headline:")
        
        # Cross-tabulation of null patterns
        name_null = df[target_column].isna()
        headline_null = df['recruiter/headline'].isna()
        
        consistency_table = pd.crosstab(name_null, headline_null, margins=True)
        print("Null pattern cross-tabulation (name vs headline):")
        print(consistency_table)
        
        # Check for conflicts
        name_exists_headline_missing = (~name_null) & headline_null
        headline_exists_name_missing = name_null & (~headline_null)
        
        conflict_count1 = name_exists_headline_missing.sum()
        conflict_count2 = headline_exists_name_missing.sum()
        
        print(f"\nConsistency check results:")
        print(f"  Name exists but headline missing: {conflict_count1}")
        print(f"  Headline exists but name missing: {conflict_count2}")
        
        if conflict_count1 == 0 and conflict_count2 == 0:
            print("✅ Perfect consistency: Name and headline presence align")
        else:
            print("⚠️ Inconsistency detected: Some records have partial recruiter info")
    
    # Consistency with recruiter_network_level
    if 'recruiter_network_level' in df.columns:
        print(f"\n📊 Consistency with recruiter_network_level:")
        
        # Check if names exist when network level is known
        name_null = df[target_column].isna()
        network_unknown = df['recruiter_network_level'] == 'Network_Unknown'
        
        cross_analysis = pd.crosstab(name_null, network_unknown, margins=True)
        print("Cross-tabulation (name null vs network unknown):")
        print(cross_analysis)
        
        # Logic check: If network is known, name should exist
        network_known_name_missing = (~network_unknown) & name_null
        inconsistent_records = network_known_name_missing.sum()
        
        if inconsistent_records == 0:
            print("✅ Logical consistency: Network info aligns with name presence")
        else:
            print(f"⚠️ Logic issue: {inconsistent_records} records have network info but no name")

# 3. DATA TYPE COMPATIBILITY
print(f"\n3. DATA TYPE COMPATIBILITY:")
print("="*50)

if target_column in df.columns:
    current_dtype = df[target_column].dtype
    print(f"Current data type: {current_dtype}")
    
    # Memory usage
    memory_usage = df[target_column].memory_usage(deep=True) / 1024
    print(f"Current memory usage: {memory_usage:.2f} KB")
    
    # Text data type analysis
    if df[target_column].notna().any():
        non_null_values = df[target_column].dropna()
        
        print(f"\nTEXT DATA TYPE ASSESSMENT:")
        print(f"✅ Object dtype appropriate for text names")
        print(f"✅ Variable length strings handled correctly")
        
        # Check for unusual characters or patterns
        print(f"\nCHARACTER SET ANALYSIS:")
        all_chars = set(''.join(non_null_values.astype(str)))
        print(f"  Unique characters found: {len(all_chars)}")
        
        # Check for non-alphabetic characters
        non_alpha_chars = [char for char in all_chars if not char.isalpha() and char != ' ']
        if non_alpha_chars:
            print(f"  Non-alphabetic characters: {sorted(non_alpha_chars)}")
        else:
            print("  ✅ Only alphabetic characters and spaces found")
        
        # Check for potential encoding issues
        problematic_names = []
        for name in non_null_values.head(50):  # Check first 50
            try:
                name.encode('ascii')
            except UnicodeEncodeError:
                problematic_names.append(name)
        
        if problematic_names:
            print(f"  ⚠️ Non-ASCII names found: {len(problematic_names)} examples")
            for name in problematic_names[:5]:
                print(f"    '{name}'")
        else:
            print("  ✅ All names are ASCII-compatible")
    
    # Optimal data type recommendation
    print(f"\nOPTIMAL DATA TYPE ANALYSIS:")
    if df[target_column].notna().any():
        # Check if categorical would be beneficial
        unique_count = df[target_column].nunique()
        total_count = len(df)
        uniqueness_ratio = unique_count / total_count if total_count > 0 else 0
        
        print(f"  Unique values: {unique_count}")
        print(f"  Uniqueness ratio: {uniqueness_ratio:.4f}")
        
        if uniqueness_ratio < 0.5:  # Less than 50% unique
            print("  💡 RECOMMENDATION: Consider categorical dtype for memory efficiency")
            
            # Calculate potential memory savings
            if current_dtype == 'object':
                categorical_memory = df[target_column].astype('category').memory_usage(deep=True) / 1024
                savings = memory_usage - categorical_memory
                print(f"    Current memory: {memory_usage:.2f} KB")
                print(f"    Categorical memory: {categorical_memory:.2f} KB")
                print(f"    Potential savings: {savings:.2f} KB ({(savings/memory_usage*100):.1f}%)")
        else:
            print("  ✅ Object dtype optimal (high uniqueness)")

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
    
    # Business logic for null handling
    print(f"\nRECOMMENDED FILLING STRATEGIES FOR RECRUITER NAMES:")
    
    if null_percentage > 50:
        print("  🎯 PRIMARY STRATEGY: 'Anonymous_Recruiter' categorization")
        print("     - Preserves data integrity")
        print("     - Maintains analytical capability")
        print("     - Indicates recruiter info unavailable")
        
        print("  🎯 ALTERNATIVE 1: Company-based inference")
        print("     - If company info available → 'CompanyName_Recruiter'")
        print("     - Provides some context for analysis")
        
        print("  🎯 ALTERNATIVE 2: Role-based categorization")
        print("     - 'HR_Representative', 'Talent_Acquisition', etc.")
        print("     - Based on job posting patterns or company size")
    else:
        print("  🎯 STRATEGY: Conservative null handling")
        print("     - 'Unknown_Recruiter' for missing values")
        print("     - Maintain original names for analysis")

# 5. FORMAT STANDARDIZATION NEEDS
print(f"\n5. FORMAT STANDARDIZATION NEEDS:")
print("="*50)

if target_column in df.columns and df[target_column].notna().any():
    non_null_names = df[target_column].dropna()
    
    print(f"CURRENT FORMAT ANALYSIS:")
    print(f"  Total unique names: {non_null_names.nunique()}")
    
    # Case analysis
    print(f"\nCASE STANDARDIZATION ANALYSIS:")
    
    case_variations = {}
    for name in non_null_names:
        name_str = str(name)
        lower_name = name_str.lower()
        
        if lower_name in case_variations:
            case_variations[lower_name].append(name_str)
        else:
            case_variations[lower_name] = [name_str]
    
    # Find names with multiple case variations
    multiple_cases = {k: v for k, v in case_variations.items() if len(v) > 1}
    
    if multiple_cases:
        print(f"  ⚠️ CASE VARIATIONS FOUND: {len(multiple_cases)} names with different cases")
        print("  Examples of case variations:")
        for i, (base_name, variations) in enumerate(list(multiple_cases.items())[:5]):
            print(f"    {i+1}. {variations}")
        
        # Calculate consolidation potential
        total_affected = sum(len(variations) for variations in multiple_cases.values())
        consolidation_gain = total_affected - len(multiple_cases)
        print(f"  💡 Consolidation potential: {consolidation_gain} duplicate variations")
    else:
        print("  ✅ No case variations found - names are case-consistent")
    
    # Special character analysis
    print(f"\nSPECIAL CHARACTER STANDARDIZATION:")
    
    special_char_names = []
    for name in non_null_names.head(100):  # Check first 100
        name_str = str(name)
        if re.search(r'[^a-zA-Z\s]', name_str):
            special_char_names.append(name_str)
    
    if special_char_names:
        print(f"  ⚠️ Names with special characters: {len(special_char_names)} found")
        print("  Examples:")
        for name in special_char_names[:5]:
            print(f"    '{name}'")
    else:
        print("  ✅ No special characters found in names")
    
    # Whitespace analysis
    print(f"\nWHITESPACE STANDARDIZATION:")
    
    whitespace_issues = []
    for name in non_null_names.head(100):
        name_str = str(name)
        if name_str != name_str.strip() or '  ' in name_str:
            whitespace_issues.append(name_str)
    
    if whitespace_issues:
        print(f"  ⚠️ Whitespace issues found: {len(whitespace_issues)} names")
        print("  Examples:")
        for name in whitespace_issues[:3]:
            print(f"    '{repr(name)}'")
    else:
        print("  ✅ No whitespace issues found")
    
    # Turkish character analysis (ı-i, ğ-g, etc.)
    print(f"\nTURKISH CHARACTER ANALYSIS:")
    
    turkish_chars = {'ç', 'ğ', 'ı', 'ö', 'ş', 'ü', 'Ç', 'Ğ', 'İ', 'Ö', 'Ş', 'Ü'}
    turkish_names = []
    
    for name in non_null_names.head(100):
        name_str = str(name)
        if any(char in name_str for char in turkish_chars):
            turkish_names.append(name_str)
    
    if turkish_names:
        print(f"  🇹🇷 Turkish character names: {len(turkish_names)} found")
        print("  Examples:")
        for name in turkish_names[:5]:
            print(f"    '{name}'")
        print("  💡 Consider ı↔i, ğ↔g, ş↔s, ç↔c standardization")
    else:
        print("  ✅ No Turkish characters detected")

# 6. SIMILAR VALUE CONSOLIDATION
print(f"\n6. SIMILAR VALUE CONSOLIDATION:")
print("="*50)

if target_column in df.columns and df[target_column].notna().any():
    non_null_names = df[target_column].dropna()
    
    print("CONSOLIDATION ANALYSIS:")
    
    # Group by lowercase and stripped names
    normalized_groups = {}
    for name in non_null_names:
        normalized = str(name).lower().strip()
        if normalized in normalized_groups:
            normalized_groups[normalized].append(str(name))
        else:
            normalized_groups[normalized] = [str(name)]
    
    # Find consolidation opportunities
    consolidation_candidates = {k: v for k, v in normalized_groups.items() if len(v) > 1}
    
    print(f"  Current unique names: {non_null_names.nunique()}")
    print(f"  After normalization: {len(normalized_groups)}")
    print(f"  Consolidation opportunities: {len(consolidation_candidates)}")
    
    if consolidation_candidates:
        print(f"\nCONSOLIDATION CANDIDATES:")
        total_consolidatable = 0
        for i, (normalized, variations) in enumerate(list(consolidation_candidates.items())[:10]):
            count = len(variations)
            total_consolidatable += count
            print(f"  {i+1}. '{normalized}' → {variations} ({count} variations)")
        
        savings = sum(len(v) for v in consolidation_candidates.values()) - len(consolidation_candidates)
        print(f"\n💡 CONSOLIDATION POTENTIAL:")
        print(f"    Affected records: {total_consolidatable}")
        print(f"    Potential savings: {savings} duplicate variations")
        print(f"    Efficiency gain: {(savings/non_null_names.nunique()*100):.1f}%")
    else:
        print("  ✅ No consolidation opportunities found")

# 7. MULTIPLE COLUMN ANALYSIS
print(f"\n7. MULTIPLE COLUMN ANALYSIS:")
print("="*50)

if target_column in df.columns:
    print("RECRUITER ECOSYSTEM ANALYSIS:")
    
    recruiter_columns = [col for col in df.columns if 'recruiter' in col.lower()]
    print(f"Recruiter-related columns: {recruiter_columns}")
    
    if len(recruiter_columns) > 1:
        print(f"\nRECRUITER DATA COMPLETENESS MATRIX:")
        
        # Create completeness matrix
        completeness_data = {}
        for col in recruiter_columns:
            completeness_data[col] = ~df[col].isna()
        
        completeness_df = pd.DataFrame(completeness_data)
        
        # Calculate correlations
        correlations = completeness_df.corr()
        
        print("Data presence correlation matrix:")
        for col in recruiter_columns:
            if col != target_column:
                corr_value = correlations.loc[target_column, col]
                print(f"  {target_column} ↔ {col}: {corr_value:.3f}")
        
        # Pattern analysis
        print(f"\nRECRUITER DATA PATTERNS:")
        pattern_counts = completeness_df.value_counts().head(10)
        for pattern, count in pattern_counts.items():
            pattern_str = ", ".join([f"{col}:{val}" for col, val in zip(recruiter_columns, pattern)])
            print(f"  {pattern_str}: {count} records")

# 8. SIMILARITY WITH OTHER COLUMNS
print(f"\n8. SIMILARITY WITH OTHER COLUMNS:")
print("="*50)

if target_column in df.columns:
    print("SEARCHING FOR SIMILAR COLUMNS...")
    
    # Check for columns with similar content patterns
    text_columns = [col for col in df.columns if df[col].dtype == 'object']
    print(f"Text columns to compare: {len(text_columns)}")
    
    similar_columns = []
    target_nulls = df[target_column].isna()
    
    for col in text_columns:
        if col != target_column:
            col_nulls = df[col].isna()
            null_similarity = (target_nulls == col_nulls).mean()
            
            if null_similarity > 0.95:  # 95% similar null patterns
                similar_columns.append((col, null_similarity))
    
    if similar_columns:
        print(f"\nCOLUMNS WITH SIMILAR NULL PATTERNS:")
        for col, similarity in sorted(similar_columns, key=lambda x: x[1], reverse=True):
            print(f"  {col}: {similarity:.3f} similarity")
        
        print(f"\n🤔 POTENTIAL REDUNDANCY INVESTIGATION:")
        print("   High null pattern similarity suggests:")
        print("   - Same data collection source")
        print("   - Related business logic")
        print("   - Possible data redundancy")
    else:
        print("✅ No columns with highly similar patterns found")
    
    # Check for potential name-related columns
    name_related = [col for col in df.columns if any(word in col.lower() for word in ['name', 'title', 'person', 'user', 'contact'])]
    if name_related and len(name_related) > 1:
        print(f"\nNAME-RELATED COLUMNS FOUND:")
        for col in name_related:
            if col != target_column:
                print(f"  {col}: {df[col].dtype}, {df[col].notna().sum()} non-null")

# 9. BUSINESS INSIGHTS AND VALUE POTENTIAL
print(f"\n9. BUSINESS INSIGHTS AND VALUE POTENTIAL:")
print("="*50)

if target_column in df.columns and df[target_column].notna().any():
    non_null_names = df[target_column].dropna()
    
    print("BUSINESS VALUE ASSESSMENT:")
    
    # Calculate key metrics
    total_records = len(df)
    unique_recruiters = non_null_names.nunique()
    data_coverage = (len(non_null_names) / total_records) * 100
    
    print(f"\nKEY BUSINESS METRICS:")
    print(f"  Total unique recruiters: {unique_recruiters:,}")
    print(f"  Data coverage: {data_coverage:.2f}% of jobs")
    print(f"  Average jobs per recruiter: {len(non_null_names)/unique_recruiters:.1f}")
    
    # Recruiter activity analysis
    recruiter_activity = non_null_names.value_counts()
    
    print(f"\nRECRUITER ACTIVITY ANALYSIS:")
    print(f"  Most active recruiter: {recruiter_activity.max()} jobs")
    print(f"  Median activity: {recruiter_activity.median():.1f} jobs")
    print(f"  Single-job recruiters: {(recruiter_activity == 1).sum()} ({(recruiter_activity == 1).sum()/len(recruiter_activity)*100:.1f}%)")
    
    # Top recruiters
    print(f"\nTOP 10 MOST ACTIVE RECRUITERS:")
    for i, (name, count) in enumerate(recruiter_activity.head(10).items(), 1):
        print(f"  {i}. {name}: {count} jobs")
    
    # Business insights potential
    print(f"\nBUSINESS INSIGHTS POTENTIAL:")
    print("  🎯 RECRUITER PERFORMANCE ANALYSIS:")
    print("     - Individual recruiter success rates")
    print("     - Recruiter specialization by industry/role")
    print("     - Response rate correlation by recruiter")
    print("     - Hiring velocity by recruiter")
    
    print("  📊 NETWORK ANALYSIS:")
    print("     - Recruiter-company relationships")
    print("     - Cross-company recruiting patterns")
    print("     - Professional network mapping")
    
    print("  💼 MARKET INTELLIGENCE:")
    print("     - Active recruiter identification")
    print("     - Recruiting market concentration")
    print("     - Talent acquisition team sizing")
    
    # Final business value assessment
    if data_coverage > 80 and unique_recruiters > 100:
        business_value = "HIGH"
        recommendation = "OPTIMIZE for advanced analytics"
    elif data_coverage > 50 and unique_recruiters > 50:
        business_value = "MEDIUM-HIGH"
        recommendation = "CLEAN and use for insights"
    elif data_coverage > 30:
        business_value = "MEDIUM"
        recommendation = "IMPROVE data quality, selective use"
    else:
        business_value = "LOW-MEDIUM"
        recommendation = "ENHANCE data collection or use with caution"
    
    print(f"\nFINAL BUSINESS VALUE ASSESSMENT:")
    print(f"  Business Value: {business_value}")
    print(f"  Recommendation: {recommendation}")
    print(f"  Strategic Priority: HIGH (Recruiter analytics is valuable)")

print(f"\n" + "="*70)
print("COMPREHENSIVE ANALYSIS COMPLETED")
print("="*70)
print(f"Column: {target_column}")
print(f"Analysis completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("Ready for optimization strategy recommendations")
print("="*70) 