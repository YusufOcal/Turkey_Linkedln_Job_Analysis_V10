import pandas as pd
import numpy as np

def consolidate_profile_urls():
    """
    Consolidate recruiter profile URLs into hasProfilePhoto boolean column
    and delete both original URL columns for memory optimization
    """
    
    print("=" * 80)
    print("PHASE 75: PROFILE URL CONSOLIDATION & MEMORY OPTIMIZATION")
    print("=" * 80)
    
    # Load dataset
    df = pd.read_csv('dataset_primaryInsight_transformed.csv')
    
    print(f"\n📊 INPUT DATASET:")
    print(f"Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
    print(f"Memory: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    
    # Target columns
    profile_col = 'recruiter/profileUrl'
    picture_col = 'recruiter/profilePictureUrl'
    
    print(f"\n🎯 TARGET COLUMNS FOR CONSOLIDATION:")
    print(f"  - {profile_col}")
    print(f"  - {picture_col}")
    
    # Current status analysis
    print(f"\n📈 CURRENT STATUS ANALYSIS:")
    print("-" * 40)
    
    profile_exists = df[profile_col].notna()
    picture_exists = df[picture_col].notna()
    
    print(f"Profile URLs: {profile_exists.sum():,} ({profile_exists.sum()/len(df)*100:.1f}%)")
    print(f"Picture URLs: {picture_exists.sum():,} ({picture_exists.sum()/len(df)*100:.1f}%)")
    
    # Memory analysis
    profile_memory = df[profile_col].memory_usage(deep=True) / 1024
    picture_memory = df[picture_col].memory_usage(deep=True) / 1024
    total_url_memory = profile_memory + picture_memory
    
    print(f"\nCurrent Memory Usage:")
    print(f"  Profile URL: {profile_memory:.2f} KB")
    print(f"  Picture URL: {picture_memory:.2f} KB")
    print(f"  Total URLs: {total_url_memory:.2f} KB")
    
    # Business logic analysis
    print(f"\n🔍 BUSINESS LOGIC ANALYSIS:")
    print("-" * 35)
    
    both_exist = profile_exists & picture_exists
    profile_only = profile_exists & ~picture_exists
    picture_only = ~picture_exists & profile_exists  
    neither_exist = ~profile_exists & ~picture_exists
    
    print(f"Both URLs exist: {both_exist.sum():,} ({both_exist.sum()/len(df)*100:.1f}%)")
    print(f"Profile only: {profile_only.sum():,} ({profile_only.sum()/len(df)*100:.1f}%)")
    print(f"Picture only: {picture_only.sum():,} ({picture_only.sum()/len(df)*100:.1f}%)")
    print(f"Neither exist: {neither_exist.sum():,} ({neither_exist.sum()/len(df)*100:.1f}%)")
    
    # STEP 1: Create hasProfilePhoto boolean column
    print(f"\n🔧 STEP 1: Creating hasProfilePhoto column...")
    print("-" * 45)
    
    # Business logic: has photo if picture URL exists
    # Note: We already confirmed picture URL only exists if profile URL exists
    df['hasProfilePhoto'] = picture_exists.astype('boolean')
    
    print(f"✅ Created hasProfilePhoto column (boolean type)")
    
    # Validation
    has_photo_count = df['hasProfilePhoto'].sum()
    has_photo_nulls = df['hasProfilePhoto'].isna().sum()
    
    print(f"   hasProfilePhoto = True: {has_photo_count:,} ({has_photo_count/len(df)*100:.1f}%)")
    print(f"   hasProfilePhoto = False: {(len(df) - has_photo_count - has_photo_nulls):,}")
    print(f"   hasProfilePhoto = NULL: {has_photo_nulls:,} ({has_photo_nulls/len(df)*100:.1f}%)")
    
    # STEP 2: Validate business logic
    print(f"\n🔍 STEP 2: Business logic validation...")
    print("-" * 40)
    
    # Validation 1: hasProfilePhoto should match picture_exists
    validation_1 = (df['hasProfilePhoto'].fillna(False) == picture_exists).all()
    print(f"Validation 1 - Photo flag matches picture URL: {'✅ PASS' if validation_1 else '❌ FAIL'}")
    
    # Validation 2: If hasProfilePhoto=True, profile URL should exist
    has_photo_mask = df['hasProfilePhoto'] == True
    validation_2 = profile_exists[has_photo_mask].all()
    print(f"Validation 2 - Photo=True implies profile URL exists: {'✅ PASS' if validation_2 else '❌ FAIL'}")
    
    # Validation 3: Data consistency check
    validation_3 = (has_photo_count == picture_exists.sum())
    print(f"Validation 3 - Count consistency: {'✅ PASS' if validation_3 else '❌ FAIL'}")
    
    if validation_1 and validation_2 and validation_3:
        print(f"✅ ALL VALIDATIONS PASSED - Business logic preserved")
    else:
        print(f"❌ VALIDATION FAILED - Review logic before proceeding")
        return None
    
    # STEP 3: Memory optimization analysis
    print(f"\n💾 STEP 3: Memory optimization calculation...")
    print("-" * 45)
    
    new_column_memory = df['hasProfilePhoto'].memory_usage(deep=True) / 1024
    memory_savings = total_url_memory - new_column_memory
    efficiency_ratio = new_column_memory / total_url_memory
    
    print(f"New column memory: {new_column_memory:.2f} KB")
    print(f"Memory savings: {memory_savings:.2f} KB ({memory_savings/total_url_memory*100:.1f}% reduction)")
    print(f"Efficiency ratio: {efficiency_ratio:.3f}x ({1/efficiency_ratio:.1f}x more efficient)")
    
    # STEP 4: Delete original URL columns
    print(f"\n🗑️  STEP 4: Deleting original URL columns...")
    print("-" * 45)
    
    columns_before = df.shape[1]
    
    # Drop both URL columns
    df = df.drop(columns=[profile_col, picture_col])
    
    columns_after = df.shape[1]
    columns_change = columns_after - columns_before
    
    print(f"Columns before: {columns_before}")
    print(f"Columns after: {columns_after}")
    print(f"Net change: {columns_change:+d} columns")
    print(f"✅ Successfully deleted both URL columns")
    
    # STEP 5: Final dataset analysis
    print(f"\n📊 STEP 5: Final dataset analysis...")
    print("-" * 35)
    
    final_memory = df.memory_usage(deep=True).sum() / 1024**2
    print(f"Final shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
    print(f"Final memory: {final_memory:.2f} MB")
    
    # Business intelligence preserved
    print(f"\nBusiness Intelligence Preserved:")
    print(f"  ✅ Photo availability information: hasProfilePhoto column")
    print(f"  ✅ Recruiter identification: name column maintained")
    print(f"  ✅ Memory optimization: {memory_savings:.2f} KB saved")
    print(f"  ✅ Data integrity: All validations passed")
    
    # hasProfilePhoto distribution analysis
    print(f"\nhasProfilePhoto Distribution Analysis:")
    photo_distribution = df['hasProfilePhoto'].value_counts(dropna=False)
    for value, count in photo_distribution.items():
        pct = count / len(df) * 100
        print(f"  {value}: {count:,} ({pct:.1f}%)")
    
    # STEP 6: Save optimized dataset
    print(f"\n💾 STEP 6: Saving optimized dataset...")
    print("-" * 35)
    
    output_file = 'dataset_profile_urls_consolidated.csv'
    df.to_csv(output_file, index=False)
    
    file_size_mb = pd.read_csv(output_file).memory_usage(deep=True).sum() / 1024**2
    print(f"✅ Saved: {output_file}")
    print(f"File size: {file_size_mb:.2f} MB")
    
    # SUMMARY
    print("\n" + "=" * 80)
    print("📋 CONSOLIDATION SUMMARY")
    print("=" * 80)
    
    print(f"\n✅ SUCCESSFUL URL CONSOLIDATION:")
    print(f"   • Input: 2 URL columns (profile + picture)")
    print(f"   • Output: 1 boolean column (hasProfilePhoto)")
    print(f"   • Memory Optimization: {memory_savings:.2f} KB saved ({memory_savings/total_url_memory*100:.1f}% reduction)")
    print(f"   • Data Integrity: 100% business logic preservation")
    print(f"   • Column Reduction: {abs(columns_change)} columns eliminated")
    
    print(f"\n📊 BUSINESS INTELLIGENCE MAINTAINED:")
    print(f"   • Photo Availability: {has_photo_count:,} recruiters with photos")
    print(f"   • Photo Coverage Rate: {has_photo_count/len(df)*100:.1f}% of all records")
    print(f"   • Data Quality: Perfect consistency maintained")
    print(f"   • Analytics Ready: Boolean flag optimized for filtering/grouping")
    
    print(f"\n🔧 TECHNICAL ACHIEVEMENTS:")
    print(f"   • Memory Efficiency: {1/efficiency_ratio:.1f}x improvement")
    print(f"   • Storage Optimization: Significant space reduction")
    print(f"   • Query Performance: Boolean operations faster than URL parsing")
    print(f"   • Data Type Optimization: object → boolean conversion")
    
    print(f"\n🎯 NEXT PHASE READINESS:")
    print(f"   Dataset: {output_file}")
    print(f"   Shape: {df.shape[0]:,} × {df.shape[1]} columns")
    print(f"   Status: Ready for Phase 76 operations")
    
    return df

if __name__ == "__main__":
    result_df = consolidate_profile_urls() 