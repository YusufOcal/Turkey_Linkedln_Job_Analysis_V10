import pandas as pd
import numpy as np
from collections import Counter

# YENİ DATASET'İ YÜKLE (Phase 68'den sonra)
df = pd.read_csv('dataset_salary_cap_type_deleted.csv')

print("=== COMP_TYPE SÜTUNU KAPSAMLI ANALİZİ ===\n")

# 1. SÜTUNUN TEMSİL ETTİĞİ ANLAM
print("1. SÜTUNUN TEMSİL ETTİĞİ ANLAM:")
print("=" * 50)
print("comp_type: Compensation Type - Maaş türünü belirtir")
print("Örnekler: 'BASE_SALARY' (yıllık maaş), 'HOURLY' (saatlik), 'CONTRACT' (sözleşmeli)")
print("Bu sütun salary_min/salary_max değerlerinin hangi türde olduğunu gösterir")
print("Business kritik: İş arayanlar için maaş türü çok önemli bilgidir\n")

# 2. TEMEL İSTATİSTİKLER
print("2. TEMEL İSTATİSTİKLER:")
print("=" * 50)
print(f"Veri tipi: {df['comp_type'].dtype}")
print(f"Toplam kayıt: {len(df)}")
print(f"Null olmayan: {df['comp_type'].notna().sum()}")
print(f"Null olan: {df['comp_type'].isna().sum()}")
print(f"Null yüzdesi: {(df['comp_type'].isna().sum() / len(df) * 100):.2f}%")
print(f"Unique değer sayısı: {df['comp_type'].nunique()}")

# 3. DEĞER DAĞILIMI VE TUTARLILIK
print(f"\n3. DEĞER DAĞILIMI VE TUTARLILIK:")
print("=" * 50)
if df['comp_type'].notna().sum() > 0:
    value_counts = df['comp_type'].value_counts(dropna=False)
    print("Değer dağılımı:")
    for value, count in value_counts.items():
        percentage = (count / len(df)) * 100
        print(f"  '{value}': {count:,} kayıt ({percentage:.2f}%)")
else:
    print("Hiç non-null değer yok!")

# 4. SALARY SÜTUNLARI İLE TUTARLILIK KONTROLÜ
print(f"\n4. SALARY SÜTUNLARI İLE TUTARLILIK:")
print("=" * 50)
salary_cols = ['salary_min', 'salary_max', 'salary/formattedBaseSalary', 'pay_period', 'currency']

print("Salary related sütunların null durumu:")
for col in salary_cols:
    if col in df.columns:
        null_count = df[col].isna().sum()
        print(f"  {col}: {null_count:,} null ({(null_count/len(df)*100):.1f}%)")

# Cross-validation: comp_type vs salary_min/max
print(f"\nComp_type vs Salary verisi tutarlılık:")
has_comp_type = df['comp_type'].notna()
has_salary = df['salary_min'].notna() | df['salary_max'].notna()

print(f"comp_type var, salary yok: {(has_comp_type & ~has_salary).sum()} kayıt")
print(f"comp_type yok, salary var: {(~has_comp_type & has_salary).sum()} kayıt")
print(f"İkisi de var: {(has_comp_type & has_salary).sum()} kayıt")
print(f"İkisi de yok: {(~has_comp_type & ~has_salary).sum()} kayıt")

consistency_score = ((has_comp_type == has_salary).sum() / len(df)) * 100
print(f"Tutarlılık skoru: {consistency_score:.1f}%")

# 5. VERİ TİPİ UYUMLULUĞU
print(f"\n5. VERİ TİPİ UYUMLULUĞU:")
print("=" * 50)
print(f"Mevcut veri tipi: {df['comp_type'].dtype}")

if df['comp_type'].notna().sum() > 0:
    print("Non-null değerlerin sample'ı:")
    sample_values = df['comp_type'].dropna().head(10)
    for i, val in enumerate(sample_values, 1):
        print(f"  {i}. '{val}' (Python type: {type(val).__name__})")
    
    # Kategorik veri için uygunluk
    unique_count = df['comp_type'].nunique()
    total_count = df['comp_type'].notna().sum()
    if unique_count > 0:
        categorization_ratio = unique_count / total_count
        print(f"\nKategorik analiz:")
        print(f"Unique/Total ratio: {categorization_ratio:.4f}")
        if categorization_ratio < 0.05:
            print("✅ Bu sütun categorical type için MÜKEMMELdir!")
        elif categorization_ratio < 0.15:
            print("✅ Bu sütun categorical type için İYİdir")
        else:
            print("⚠️ Categorical type için uygun olmayabilir")

# 6. FORMAT TUTARLILIK KONTROLÜ
print(f"\n6. FORMAT TUTARLILIK VE STANDARDİZASYON:")
print("=" * 50)

if df['comp_type'].notna().sum() > 0:
    unique_values = df['comp_type'].dropna().unique()
    print("Tüm unique değerler:")
    
    # Format analizi
    format_issues = []
    case_issues = []
    
    for val in unique_values:
        if isinstance(val, str):
            print(f"  '{val}' (uzunluk: {len(val)})")
            
            # Büyük/küçük harf kontrolü
            if val != val.upper() and val != val.lower():
                case_issues.append(val)
            
            # Boşluk/karakter kontrolü
            if val.strip() != val:
                format_issues.append(f"'{val}' - baştaki/sondaki boşluk")
            if '  ' in val:
                format_issues.append(f"'{val}' - çift boşluk")
    
    print(f"\nFormat sorunları tespit edildi:")
    if format_issues:
        for issue in format_issues:
            print(f"  ⚠️ {issue}")
    else:
        print("  ✅ Format sorunları yok")
    
    print(f"\nBüyük/küçük harf tutarsızlıkları:")
    if case_issues:
        for issue in case_issues:
            print(f"  ⚠️ '{issue}' - Karışık case")
    else:
        print("  ✅ Case tutarlılığı mükemmel")

# 7. BENZER DEĞERLER ANALİZİ
print(f"\n7. BENZER DEĞERLER VE BİRLEŞTİRME ÖNERİLERİ:")
print("=" * 50)

if df['comp_type'].notna().sum() > 0:
    values = df['comp_type'].dropna().tolist()
    
    # Normalize edilmiş değerler
    normalized_groups = {}
    for val in set(values):
        if isinstance(val, str):
            normalized = val.strip().upper().replace('_', '').replace('-', '').replace(' ', '')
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

# 8. DİĞER SÜTUNLARLA BENZERLIK KONTROLÜ
print(f"\n8. DİĞER SÜTUNLARLA BENZERLIK:")
print("=" * 50)

# Potansiyel benzer sütunları kontrol et
similar_columns = ['pay_period', 'employmentStatus', 'currency']
print("Benzer sütunlarla karşılaştırma:")

for col in similar_columns:
    if col in df.columns:
        # Null pattern benzerliği
        comp_nulls = df['comp_type'].isna()
        other_nulls = df[col].isna()
        null_similarity = (comp_nulls == other_nulls).mean()
        
        print(f"\n{col} ile karşılaştırma:")
        print(f"  Null pattern benzerliği: {null_similarity:.3f}")
        
        if null_similarity > 0.95:
            print(f"  🚨 ÇOK YÜKSEK null pattern benzerliği - İncelenmeli!")
        
        # Non-null değerlerde overlap kontrolü
        if df['comp_type'].notna().sum() > 0 and df[col].notna().sum() > 0:
            comp_values = set(df['comp_type'].dropna().astype(str))
            other_values = set(df[col].dropna().astype(str))
            overlap = comp_values.intersection(other_values)
            if overlap:
                print(f"  🔄 Ortak değerler: {overlap}")

# 9. ÇOĞULLAŞMA KONTROLÜ
print(f"\n9. ÇOĞULLAŞMA (MULTIPLE COLUMNS) KONTROLÜ:")
print("=" * 50)

# comp_type ile başlayan sütunları ara
comp_related_cols = [col for col in df.columns if 'comp' in col.lower() and 'type' in col.lower()]
comp_related_cols.extend([col for col in df.columns if col.startswith('compensationType')])
comp_related_cols.extend([col for col in df.columns if 'compensation' in col.lower() and 'type' in col.lower()])

print(f"Comp_type ile ilgili sütunlar: {comp_related_cols}")

if len(comp_related_cols) > 1:
    print("🔄 Çoklu comp_type sütunu tespit edildi - Consolidation gerekebilir")
else:
    print("✅ Tek comp_type sütunu - Çoğullaşma sorunu yok")

# 10. DOLDURMA ÖNERİLERİ
print(f"\n10. NULL DEĞER DOLDURMA ÖNERİLERİ:")
print("=" * 50)

null_count = df['comp_type'].isna().sum()
if null_count > 0:
    print(f"Null değer: {null_count:,} ({(null_count/len(df)*100):.1f}%)")
    
    # Strategy 1: Salary range ile tahmin
    print("\nDoldurma stratejileri:")
    print("1. SALARY RANGE BAZLI TAHMİN:")
    non_null_comp = df[df['comp_type'].notna()]
    if len(non_null_comp) > 0:
        # Salary range'e göre comp_type pattern'i
        for comp_val in non_null_comp['comp_type'].unique():
            subset = non_null_comp[non_null_comp['comp_type'] == comp_val]
            avg_salary = subset['salary_min'].mean() if subset['salary_min'].notna().sum() > 0 else 'N/A'
            print(f"   '{comp_val}': Ortalama salary_min = {avg_salary}")
    
    print("\n2. DEFAULT DEĞER STRATEJİSİ:")
    print("   Most frequent değer ile doldur")
    
    print("\n3. BUSINESS LOGIC STRATEJİSİ:")
    print("   Eğer salary_min/max var ise -> 'BASE_SALARY'")
    print("   Eğer sadece salary/formattedBaseSalary var ise -> format'a göre")
else:
    print("✅ Null değer yok - Doldurma gerekmiyor")

print(f"\n" + "="*70)
print("ANALİZ TAMAMLANDI - ÖNERİLER VE SONUÇLAR HAZIR")
print("="*70) 