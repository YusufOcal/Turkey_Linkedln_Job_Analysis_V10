import pandas as pd
import numpy as np
from collections import Counter
import re
from urllib.parse import urlparse, parse_qs

def analyze_recruiter_profile_urls():
    """
    Comprehensive dual-column analysis of recruiter profile URLs:
    - recruiter/profilePictureUrl
    - recruiter/profileUrl
    
    Following specific criteria:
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
    print("PHASE 75: RECRUITER PROFILE URLS COMPREHENSIVE DUAL ANALYSIS")
    print("=" * 80)
    
    # Load the transformed dataset
    df = pd.read_csv('dataset_primaryInsight_transformed.csv')
    
    print(f"\n📊 DATASET OVERVIEW:")
    print(f"Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
    print(f"Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    
    # Check target columns exist
    target_cols = ['recruiter/profilePictureUrl', 'recruiter/profileUrl']
    missing_cols = [col for col in target_cols if col not in df.columns]
    
    if missing_cols:
        print(f"\n❌ ERROR: Columns not found: {missing_cols}")
        print("Available recruiter columns:")
        recruiter_cols = [col for col in df.columns if 'recruiter' in col.lower()]
        for col in recruiter_cols:
            print(f"  - {col}")
        return
    
    print(f"\n🎯 TARGET COLUMNS: {len(target_cols)} LinkedIn Profile URL Columns")
    print("=" * 60)
    
    # 1. COLUMN MEANING AND REPRESENTATION
    print("\n1️⃣ COLUMN MEANING & REPRESENTATION:")
    print("-" * 40)
    
    for i, col in enumerate(target_cols, 1):
        print(f"\n{i}.{col.split('/')[-1].upper()}:")
        col_data = df[col]
        
        print(f"   Data Type: {col_data.dtype}")
        print(f"   Total Records: {len(col_data):,}")
        print(f"   Non-null Records: {col_data.notna().sum():,} ({col_data.notna().sum()/len(col_data)*100:.2f}%)")
        print(f"   Null Records: {col_data.isna().sum():,} ({col_data.isna().sum()/len(col_data)*100:.2f}%)")
        
        # Sample values for understanding
        non_null_values = col_data.dropna()
        if len(non_null_values) > 0:
            print(f"   Unique Values: {non_null_values.nunique():,}")
            print(f"   Sample Values (first 3):")
            for j, value in enumerate(non_null_values.head(3).unique()):
                print(f"     {j+1}. '{value[:80]}{'...' if len(str(value)) > 80 else ''}'")
            
            # URL length analysis
            value_lengths = non_null_values.astype(str).str.len()
            print(f"   URL Length Statistics:")
            print(f"     Min Length: {value_lengths.min()}")
            print(f"     Max Length: {value_lengths.max()}")
            print(f"     Mean Length: {value_lengths.mean():.1f}")
            print(f"     Median Length: {value_lengths.median():.1f}")
    
    # Business meaning explanation
    print(f"\n📋 BUSINESS MEANING:")
    print(f"   • profileUrl: LinkedIn recruiter's public profile page URL")
    print(f"   • profilePictureUrl: Direct URL to recruiter's profile image")
    print(f"   • Purpose: Recruiter identification, verification, and professional branding")
    print(f"   • Relationship: Profile picture URL typically derived from profile URL")
    
    # 2. DATA CONSISTENCY AND CROSS-COLUMN COMPARISON
    print("\n2️⃣ DATA CONSISTENCY & CROSS-COLUMN COMPARISON:")
    print("-" * 50)
    
    # Cross-column null pattern analysis
    profile_url_exists = df['recruiter/profileUrl'].notna()
    picture_url_exists = df['recruiter/profilePictureUrl'].notna()
    
    print(f"Cross-Column Null Patterns:")
    print(f"  Profile URL exists: {profile_url_exists.sum():,} ({profile_url_exists.sum()/len(df)*100:.1f}%)")
    print(f"  Picture URL exists: {picture_url_exists.sum():,} ({picture_url_exists.sum()/len(df)*100:.1f}%)")
    
    # Logical consistency analysis
    both_exist = profile_url_exists & picture_url_exists
    profile_only = profile_url_exists & ~picture_url_exists
    picture_only = ~profile_url_exists & picture_url_exists
    neither = ~profile_url_exists & ~picture_url_exists
    
    print(f"\nLogical Consistency Matrix:")
    print(f"  Both URLs exist: {both_exist.sum():,} ({both_exist.sum()/len(df)*100:.1f}%)")
    print(f"  Profile URL only: {profile_only.sum():,} ({profile_only.sum()/len(df)*100:.1f}%)")
    print(f"  Picture URL only: {picture_only.sum():,} ({picture_only.sum()/len(df)*100:.1f}%)")
    print(f"  Neither exists: {neither.sum():,} ({neither.sum()/len(df)*100:.1f}%)")
    
    # Logic validation
    if picture_only.sum() > 0:
        print(f"   ⚠️ INCONSISTENCY DETECTED: {picture_only.sum()} records have picture URL without profile URL")
        print(f"      This violates LinkedIn URL structure logic!")
    else:
        print(f"   ✅ LOGICAL CONSISTENCY: No picture URLs exist without profile URLs")
    
    # Compare with recruiter/name
    if 'recruiter/name' in df.columns:
        name_exists = df['recruiter/name'].notna()
        print(f"\nCross-Reference with recruiter/name:")
        print(f"  Name exists: {name_exists.sum():,}")
        
        # When name exists, do URLs exist?
        name_profile_both = name_exists & profile_url_exists
        name_no_profile = name_exists & ~profile_url_exists
        
        print(f"  Name + Profile URL: {name_profile_both.sum():,} ({name_profile_both.sum()/name_exists.sum()*100:.1f}% of named recruiters)")
        print(f"  Name but no Profile URL: {name_no_profile.sum():,} ({name_no_profile.sum()/name_exists.sum()*100:.1f}% of named recruiters)")
    
    # 3. DATA TYPE COMPATIBILITY
    print("\n3️⃣ DATA TYPE COMPATIBILITY:")
    print("-" * 35)
    
    for col in target_cols:
        print(f"\n{col.split('/')[-1].upper()}:")
        col_data = df[col].dropna()
        
        if len(col_data) > 0:
            print(f"   Current Data Type: {df[col].dtype}")
            print(f"   All values are strings: {all(isinstance(val, str) for val in col_data.head(100))}")
            
            # URL validation sample
            sample_size = min(100, len(col_data))
            valid_urls = 0
            linkedin_urls = 0
            
            for url in col_data.head(sample_size):
                str_url = str(url).strip()
                try:
                    parsed = urlparse(str_url)
                    if parsed.scheme and parsed.netloc:
                        valid_urls += 1
                        if 'linkedin.com' in parsed.netloc.lower():
                            linkedin_urls += 1
                except:
                    pass
            
            print(f"   Valid URLs (sample): {valid_urls}/{sample_size} ({valid_urls/sample_size*100:.1f}%)")
            print(f"   LinkedIn URLs (sample): {linkedin_urls}/{valid_urls} ({linkedin_urls/valid_urls*100:.1f}% of valid)")
            
            if valid_urls / sample_size > 0.95:
                print(f"   ✅ RECOMMENDATION: Keep as object/string type")
            else:
                print(f"   ⚠️ RECOMMENDATION: Investigate URL format issues")
    
    # 4. NULL DENSITY ANALYSIS
    print("\n4️⃣ NULL DENSITY ANALYSIS:")
    print("-" * 30)
    
    for col in target_cols:
        null_percentage = df[col].isna().sum() / len(df) * 100
        print(f"\n{col.split('/')[-1].upper()}:")
        print(f"   Null Percentage: {null_percentage:.2f}%")
        
        if null_percentage > 70:
            print("   ⚠️ HIGH NULL DENSITY: Consider column elimination or major data acquisition")
        elif null_percentage > 40:
            print("   ⚠️ MODERATE NULL DENSITY: Investigate filling strategies")
        else:
            print("   ✅ ACCEPTABLE NULL DENSITY: Standard filling approaches applicable")
    
    print(f"\nNull Filling Recommendations:")
    print(f"   • URLs cannot be artificially generated - preserve null values")
    print(f"   • Consider data acquisition from LinkedIn if recruiter names exist")
    
    # 5. FORMAT STANDARDIZATION
    print("\n5️⃣ FORMAT STANDARDIZATION:")
    print("-" * 32)
    
    for col in target_cols:
        non_null_values = df[col].dropna()
        if len(non_null_values) > 0:
            print(f"\n{col.split('/')[-1].upper()}:")
            
            # Protocol analysis
            sample_values = non_null_values.astype(str)
            https_count = sample_values.str.contains(r'^https://', case=False).sum()
            http_count = sample_values.str.contains(r'^http://', case=False).sum()
            no_protocol = len(sample_values) - https_count - http_count
            
            print(f"   HTTPS: {https_count} ({https_count/len(sample_values)*100:.1f}%)")
            print(f"   HTTP: {http_count} ({http_count/len(sample_values)*100:.1f}%)")
            print(f"   No protocol: {no_protocol} ({no_protocol/len(sample_values)*100:.1f}%)")
            
            # LinkedIn-specific patterns
            linkedin_count = sample_values.str.contains(r'linkedin\.com', case=False).sum()
            print(f"   LinkedIn URLs: {linkedin_count} ({linkedin_count/len(sample_values)*100:.1f}%)")
    
    # 6. MULTIPLE COLUMN ANALYSIS
    print("\n6️⃣ MULTIPLE COLUMN ANALYSIS:")
    print("-" * 32)
    
    print(f"URL Relationship Analysis:")
    print(f"   Both columns represent LinkedIn URLs with different purposes")
    print(f"   Profile URL: Direct link to recruiter's LinkedIn profile")
    print(f"   Picture URL: Direct link to profile image hosted on LinkedIn")
    
    # Check derivation potential
    if both_exist.sum() > 10:
        sample_both = df[both_exist].head(10)
        derivation_possible = 0
        
        for idx, row in sample_both.iterrows():
            profile_url = str(row['recruiter/profileUrl'])
            picture_url = str(row['recruiter/profilePictureUrl'])
            
            if 'linkedin.com' in profile_url.lower() and 'linkedin.com' in picture_url.lower():
                derivation_possible += 1
        
        derivation_rate = derivation_possible / len(sample_both) * 100
        print(f"   Same platform usage: {derivation_rate:.1f}% (LinkedIn)")
        
        if derivation_rate > 80:
            print(f"   🔧 POTENTIAL OPTIMIZATION: High platform consistency detected")
    
    # 7. SIMILARITY ANALYSIS
    print("\n7️⃣ SIMILARITY ANALYSIS:")
    print("-" * 28)
    
    # Null pattern similarity between the two URL columns
    profile_nulls = df['recruiter/profileUrl'].isna()
    picture_nulls = df['recruiter/profilePictureUrl'].isna()
    
    null_similarity = (profile_nulls == picture_nulls).sum() / len(df) * 100
    print(f"Null Pattern Similarity between URL columns: {null_similarity:.1f}%")
    
    if null_similarity > 90:
        print(f"   ⚠️ HIGH SIMILARITY: {null_similarity:.1f}% - Consider column redundancy")
    elif null_similarity > 70:
        print(f"   🟡 MODERATE SIMILARITY: {null_similarity:.1f}% - Related but distinct")
    else:
        print(f"   ✅ LOW SIMILARITY: {null_similarity:.1f}% - Independent columns")
    
    # Compare with other recruiter columns
    recruiter_cols = [col for col in df.columns if 'recruiter' in col.lower() and col not in target_cols]
    
    print(f"\nSimilarity with other recruiter columns:")
    for target_col in target_cols:
        target_nulls = df[target_col].isna()
        max_similarity = 0
        most_similar_col = None
        
        for comp_col in recruiter_cols[:3]:  # Check top 3
            comp_nulls = df[comp_col].isna()
            similarity = (target_nulls == comp_nulls).sum() / len(df) * 100
            if similarity > max_similarity:
                max_similarity = similarity
                most_similar_col = comp_col
        
        print(f"   {target_col.split('/')[-1]}: {max_similarity:.1f}% with {most_similar_col}")
    
    # 8. BUSINESS INSIGHTS & RECOMMENDATIONS
    print("\n8️⃣ BUSINESS INSIGHTS & RECOMMENDATIONS:")
    print("-" * 45)
    
    # URL availability analysis
    total_recruiters = df['recruiter/name'].notna().sum() if 'recruiter/name' in df.columns else len(df)
    recruiters_with_urls = profile_url_exists.sum()
    
    print(f"URL Coverage Analysis:")
    print(f"   Total recruiters: {total_recruiters:,}")
    print(f"   Recruiters with profile URLs: {recruiters_with_urls:,}")
    
    if total_recruiters > 0:
        url_coverage = recruiters_with_urls / total_recruiters * 100
        print(f"   URL coverage rate: {url_coverage:.1f}%")
        
        if url_coverage < 30:
            print(f"   🔴 LOW COVERAGE: Limited business value")
        elif url_coverage < 70:
            print(f"   🟡 MODERATE COVERAGE: Data enhancement opportunity")
        else:
            print(f"   🟢 HIGH COVERAGE: Good data completeness")
    
    # Business value assessment
    print(f"\nBusiness Value Assessment:")
    if recruiters_with_urls > 1000:
        print(f"   🟢 HIGH BUSINESS VALUE: Extensive URL data enables:")
    elif recruiters_with_urls > 100:
        print(f"   🟡 MODERATE BUSINESS VALUE: Sufficient URL data enables:")
    else:
        print(f"   🔴 LOW BUSINESS VALUE: Limited URL data")
        
    if recruiters_with_urls > 100:
        print(f"      • Recruiter verification and authenticity checking")
        print(f"      • LinkedIn profile quality assessment")
        print(f"      • Professional network analysis")
        print(f"      • Data enrichment opportunities")
    
    # SUMMARY AND RECOMMENDATIONS
    print("\n" + "=" * 80)
    print("📋 EXECUTIVE SUMMARY & RECOMMENDATIONS")
    print("=" * 80)
    
    print(f"\nColumn Status:")
    for col in target_cols:
        count = df[col].notna().sum()
        pct = count / len(df) * 100
        quality = "Good" if pct > 30 else "Poor"
        print(f"   {col}: {count:,} records ({pct:.1f}%) - {quality}")
    
    print(f"\nKey Findings:")
    if picture_only.sum() > 0:
        print(f"   ⚠️ Data inconsistency: {picture_only.sum()} picture URLs without profile URLs")
    else:
        print(f"   ✅ Logical consistency maintained")
    
    print(f"   📊 Null similarity: {null_similarity:.1f}% between URL columns")
    
    print(f"\nFinal Recommendations:")
    print("1. Preserve null values - URLs cannot be artificially generated")
    print("2. Standardize URLs to HTTPS protocol")
    print("3. Implement URL validation for data quality")
    print("4. Use for recruiter verification and authenticity scoring")
    
    if null_similarity > 95 and picture_only.sum() == 0:
        print("5. ⚠️ CONSIDER COLUMN CONSOLIDATION: Very high similarity detected")
    
    return df

if __name__ == "__main__":
    analyze_recruiter_profile_urls() 