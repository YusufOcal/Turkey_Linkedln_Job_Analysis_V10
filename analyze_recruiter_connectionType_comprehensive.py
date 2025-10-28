import pandas as pd
import numpy as np
from collections import Counter
import re

# Load dataset from Phase 70
df = pd.read_csv('dataset_columns_renamed.csv')

print("=== RECRUITER/CONNECTIONTYPE SÜTUNU KAPSAMLI ANALİZİ ===\n")

# 1. SÜTUNUN TEMSİL ETTİĞİ ANLAM
print("1. SÜTUNUN TEMSİL ETTİĞİ ANLAM:")
print("=" * 60)
print("recruiter/connectionType: Rekrütörün LinkedIn'deki bağlantı türünü belirtir")
print("Örnekler: '1st' (1. dereceden bağlantı), '2nd' (2. derece), '3rd' (3. derece)")
print("LinkedIn network connection hierarchy'sini temsil eder")
print("Business kritik: İş arayanlar için bağlantı mesafesi önemli networking bilgisidir")
print("Hiring manager ile olan network proximity'yi gösterir\n")

# 2. TEMEL İSTATİSTİKLER
print("2. TEMEL İSTATİSTİKLER:")
print("=" * 60)
print(f"Veri tipi: {df['recruiter/connectionType'].dtype}")
print(f"Toplam kayıt: {len(df)}")
print(f"Null olmayan: {df['recruiter/connectionType'].notna().sum()}")
print(f"Null olan: {df['recruiter/connectionType'].isna().sum()}")
print(f"Null yüzdesi: {(df['recruiter/connectionType'].isna().sum() / len(df) * 100):.2f}%")
print(f"Unique değer sayısı: {df['recruiter/connectionType'].nunique()}")

# 3. DEĞER DAĞILIMI VE TUTARLILIK
print(f"\n3. DEĞER DAĞILIMI VE TUTARLILIK:")
print("=" * 60)
if df['recruiter/connectionType'].notna().sum() > 0:
    value_counts = df['recruiter/connectionType'].value_counts(dropna=False)
    print("Değer dağılımı:")
    for value, count in value_counts.items():
        percentage = (count / len(df)) * 100
        if pd.isna(value):
            print(f"  NULL: {count:,} kayıt ({percentage:.2f}%)")
        else:
            print(f"  '{value}': {count:,} kayıt ({percentage:.2f}%)")
    
    # LinkedIn connection type validation
    print(f"\nLinkedIn Connection Type Validation:")
    expected_values = ['1st', '2nd', '3rd', '3rd+', 'OUT_OF_NETWORK', None]
    actual_values = set(df['recruiter/connectionType'].dropna().unique())
    
    print(f"Expected LinkedIn connection types: {expected_values}")
    print(f"Actual values found: {actual_values}")
    
    unexpected_values = actual_values - set(['1st', '2nd', '3rd', '3rd+', 'OUT_OF_NETWORK'])
    if unexpected_values:
        print(f"⚠️ Unexpected values detected: {unexpected_values}")
    else:
        print(f"✅ All values match LinkedIn connection type standards")
else:
    print("Hiç non-null değer yok!")

# 4. VERİ TİPİ UYUMLULUĞU
print(f"\n4. VERİ TİPİ UYUMLULUĞU:")
print("=" * 60)
print(f"Mevcut veri tipi: {df['recruiter/connectionType'].dtype}")

if df['recruiter/connectionType'].notna().sum() > 0:
    print("Non-null değerlerin sample'ı:")
    sample_values = df['recruiter/connectionType'].dropna().head(10)
    for i, val in enumerate(sample_values, 1):
        print(f"  {i}. '{val}' (Python type: {type(val).__name__})")
    
    # Kategorik veri analizi
    unique_count = df['recruiter/connectionType'].nunique()
    total_count = df['recruiter/connectionType'].notna().sum()
    if unique_count > 0:
        categorization_ratio = unique_count / total_count
        print(f"\nKategorik analiz:")
        print(f"Unique/Total ratio: {categorization_ratio:.6f}")
        if categorization_ratio < 0.01:
            print("✅ Bu sütun categorical type için MÜKEMMELdir!")
            print("   Tavsiye: pd.Categorical veya 'category' dtype kullan")
        elif categorization_ratio < 0.05:
            print("✅ Bu sütun categorical type için İYİdir")
        else:
            print("⚠️ Categorical type için uygunluk düşük")

# 5. RECRUITER İLE İLGİLİ DİĞER SÜTUNLARLA TUTARLILIK
print(f"\n5. RECRUITER NAMESPACE İLE TUTARLILIK:")
print("=" * 60)

recruiter_cols = [col for col in df.columns if 'recruiter' in col.lower()]
print(f"Recruiter ile ilgili sütunlar: {recruiter_cols}")

print(f"\nRecruiter sütunları null pattern analizi:")
for col in recruiter_cols:
    if col in df.columns:
        null_count = df[col].isna().sum()
        print(f"  {col}: {null_count:,} null ({(null_count/len(df)*100):.1f}%)")

# Cross-validation: recruiter bilgisi tutarlılığı
print(f"\nRecruiter data consistency check:")
has_connection_type = df['recruiter/connectionType'].notna()
has_recruiter_name = df['recruiter/name'].notna() if 'recruiter/name' in df.columns else pd.Series([False]*len(df))
has_recruiter_headline = df['recruiter/headline'].notna() if 'recruiter/headline' in df.columns else pd.Series([False]*len(df))

print(f"Connection type var, name yok: {(has_connection_type & ~has_recruiter_name).sum()} kayıt")
print(f"Connection type yok, name var: {(~has_connection_type & has_recruiter_name).sum()} kayıt")
print(f"İkisi de var: {(has_connection_type & has_recruiter_name).sum()} kayıt")
print(f"İkisi de yok: {(~has_connection_type & ~has_recruiter_name).sum()} kayıt")

# 6. FORMAT TUTARLILIK VE STANDARDİZASYON
print(f"\n6. FORMAT TUTARLILIK VE STANDARDİZASYON:")
print("=" * 60)

if df['recruiter/connectionType'].notna().sum() > 0:
    unique_values = df['recruiter/connectionType'].dropna().unique()
    print("Tüm unique değerler:")
    
    format_issues = []
    case_issues = []
    
    for val in unique_values:
        if isinstance(val, str):
            print(f"  '{val}' (uzunluk: {len(val)})")
            
            # Format kontrolü
            if val.strip() != val:
                format_issues.append(f"'{val}' - baştaki/sondaki boşluk")
            if '  ' in val:
                format_issues.append(f"'{val}' - çift boşluk")
            
            # Case sensitivity kontrolü
            if val.islower() and val not in ['1st', '2nd', '3rd']:
                case_issues.append(f"'{val}' - küçük harf")
            elif val.isupper() and len(val) > 3:
                case_issues.append(f"'{val}' - büyük harf")
    
    print(f"\nFormat sorunları:")
    if format_issues:
        for issue in format_issues:
            print(f"  ⚠️ {issue}")
    else:
        print("  ✅ Format sorunları yok")
    
    print(f"\nCase tutarlılığı:")
    if case_issues:
        for issue in case_issues:
            print(f"  ⚠️ {issue}")
    else:
        print("  ✅ Case tutarlılığı uygun")

# 7. BENZER DEĞERLER VE BİRLEŞTİRME ANALİZİ
print(f"\n7. BENZER DEĞERLER VE BİRLEŞTİRME:")
print("=" * 60)

if df['recruiter/connectionType'].notna().sum() > 0:
    values = df['recruiter/connectionType'].dropna().tolist()
    
    # Normalize edilmiş gruplar
    normalized_groups = {}
    for val in set(values):
        if isinstance(val, str):
            # LinkedIn connection normalization
            normalized = val.strip().lower().replace('_', '').replace('-', '').replace(' ', '')
            if normalized not in normalized_groups:
                normalized_groups[normalized] = []
            normalized_groups[normalized].append(val)
    
    print("Normalize edilmiş gruplar:")
    consolidation_needed = False
    for norm_key, orig_vals in normalized_groups.items():
        if len(orig_vals) > 1:
            consolidation_needed = True
            print(f"  🔄 '{norm_key}' grubu: {orig_vals} -> BİRLEŞTİRİLMELİ")
        else:
            print(f"  ✅ '{norm_key}': {orig_vals}")
    
    if not consolidation_needed:
        print("  ✅ Birleştirme gerektiren benzer değer yok")

# 8. ÇOĞULLAŞMA KONTROLÜ
print(f"\n8. ÇOĞULLAŞMA (MULTIPLE COLUMNS) KONTROLÜ:")
print("=" * 60)

# Connection type ile ilgili başka sütunlar var mı?
connection_related_cols = [col for col in df.columns if 'connection' in col.lower() or 'network' in col.lower()]
print(f"Connection/network ile ilgili sütunlar: {connection_related_cols}")

if len(connection_related_cols) > 1:
    print("🔄 Çoklu connection sütunu tespit edildi - Analiz gerekebilir")
else:
    print("✅ Tek connection sütunu - Çoğullaşma sorunu yok")

# 9. DİĞER SÜTUNLARLA BENZERLIK
print(f"\n9. DİĞER SÜTUNLARLA BENZERLIK:")
print("=" * 60)

# Potansiyel benzer sütunları kontrol et
similar_pattern_cols = [col for col in df.columns if any(keyword in col.lower() for keyword in ['type', 'status', 'level', 'category'])]
print(f"Benzer pattern sütunlar (type/status/level): {similar_pattern_cols[:10]}")

# Null pattern benzerliği
print(f"\nNull pattern benzerlik analizi:")
conn_nulls = df['recruiter/connectionType'].isna()

for col in ['employmentStatus', 'recruiter/isPremium', 'isPromoted'][:3]:
    if col in df.columns:
        other_nulls = df[col].isna()
        null_similarity = (conn_nulls == other_nulls).mean()
        print(f"  {col}: {null_similarity:.3f} null pattern similarity")
        
        if null_similarity > 0.95:
            print(f"    🚨 ÇOK YÜKSEK null pattern benzerliği!")

# 10. NULL DEĞER DOLDURMA ÖNERİLERİ
print(f"\n10. NULL DEĞER DOLDURMA ÖNERİLERİ:")
print("=" * 60)

null_count = df['recruiter/connectionType'].isna().sum()
if null_count > 0:
    print(f"Null değer: {null_count:,} ({(null_count/len(df)*100):.1f}%)")
    
    print(f"\nDoldurma stratejileri:")
    print("1. BUSINESS LOGIC BAZLI:")
    print("   - Eğer recruiter/name var ise -> 'OUT_OF_NETWORK' (default)")
    print("   - Eğer recruiter bilgisi tamamen yok ise -> 'NOT_APPLICABLE'")
    
    print("\n2. STATISTICAL IMPUTATION:")
    if df['recruiter/connectionType'].notna().sum() > 0:
        most_frequent = df['recruiter/connectionType'].mode().iloc[0] if len(df['recruiter/connectionType'].mode()) > 0 else 'N/A'
        print(f"   - Most frequent değer: '{most_frequent}'")
    
    print("\n3. CONTEXTUAL FILLING:")
    print("   - Job posting source'a göre (internal vs external)")
    print("   - Company size'a göre pattern analizi")
    
else:
    print("✅ Null değer yok - Doldurma gerekmiyor")

# 11. INSIGHT POTANSİYELİ
print(f"\n11. BUSINESS INSIGHT POTANSİYELİ:")
print("=" * 60)

if df['recruiter/connectionType'].notna().sum() > 0:
    print("Çıkarılabilecek mantıklı insights:")
    
    print("\n📊 NETWORK ANALYSIS INSIGHTS:")
    print("   • Network proximity vs hire success rate")
    print("   • 1st degree connections get faster responses")
    print("   • Job application success by connection level")
    
    print("\n📈 HIRING PATTERN INSIGHTS:")
    print("   • Company hiring preference (internal network vs external)")
    print("   • Recruiter networking strategy analysis")
    print("   • Industry-specific connection patterns")
    
    print("\n🎯 STRATEGIC INSIGHTS:")
    print("   • Job seekers: Target 1st/2nd degree connections")
    print("   • Recruiters: Network expansion opportunities")
    print("   • Companies: Internal referral program effectiveness")
    
    # Sample analysis
    connection_dist = df['recruiter/connectionType'].value_counts(normalize=True)
    print(f"\n📋 CURRENT DISTRIBUTION INSIGHTS:")
    for conn_type, percentage in connection_dist.items():
        if pd.notna(conn_type):
            print(f"   • {conn_type}: {percentage:.1%} of connections")
            if conn_type == '1st' and percentage > 0.3:
                print("     → Strong internal network hiring trend")
            elif conn_type == 'OUT_OF_NETWORK' and percentage > 0.5:
                print("     → External talent acquisition focus")

else:
    print("⚠️ Insufficient data for insight generation")

print(f"\n" + "="*70)
print("ANALİZ TAMAMLANDI - ÖNERİLER VE SONUÇLAR HAZIR")
print("="*70) 