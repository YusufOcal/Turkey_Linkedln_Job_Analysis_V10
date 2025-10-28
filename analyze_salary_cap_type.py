import pandas as pd
import numpy as np

# Dataset'i yükle
df = pd.read_csv('data_cleaning_completed_dataset.csv')

print("=== SALARY_CAP_TYPE SÜTUNU DETAYLI ANALİZİ ===\n")

# 1. TEMEL BİLGİLER
print("1. SÜTUNUN TEMSİL ETTİĞİ ANLAM:")
print("salary_cap_type: Maaş sınırlandırma/kap türünü belirtir")
print("Bu sütun muhtemelen salary_min/salary_max değerlerinin nasıl belirlediğini gösterir")

print(f"\n2. TEMEL İSTATİSTİKLER:")
print(f"Veri tipi: {df['salary_cap_type'].dtype}")
print(f"Toplam kayıt: {len(df)}")
print(f"Null olmayan: {df['salary_cap_type'].notna().sum()}")
print(f"Null olan: {df['salary_cap_type'].isna().sum()}")
print(f"Null yüzdesi: {(df['salary_cap_type'].isna().sum() / len(df) * 100):.2f}%")

print(f"\n3. UNIQUE DEĞERLER VE DAĞILIMI:")
unique_vals = df['salary_cap_type'].value_counts(dropna=False)
print(unique_vals)

print(f"\n4. ÖRNEK VERİLER (İLK 10 SATIR):")
sample_cols = ['salary_cap_type', 'salary_min', 'salary_max', 'salary/formattedBaseSalary', 'comp_type']
print(df[sample_cols].head(10))

print(f"\n5. SALARY İLE İLGİLİ SÜTUNLARLA KARŞILAŞTIRMA:")
salary_related = ['salary_cap_type', 'salary_min', 'salary_max', 'comp_type', 'pay_period', 'currency']
for col in salary_related:
    null_count = df[col].isna().sum()
    print(f"{col}: {null_count} null ({(null_count/len(df)*100):.1f}%)")

print(f"\n6. VERİ TİPİ UYUMLULUĞU KONTROLÜ:")
print(f"Mevcut tip: {df['salary_cap_type'].dtype}")
print("İçerik örnekleri:")
non_null_samples = df['salary_cap_type'].dropna().head(20)
for i, val in enumerate(non_null_samples):
    print(f"  {i+1}. '{val}' (tip: {type(val).__name__})")

print(f"\n7. FORMAT TUTARLILIK KONTROLÜ:")
if df['salary_cap_type'].notna().sum() > 0:
    unique_formats = df['salary_cap_type'].dropna().unique()
    print("Benzersiz format türleri:")
    for fmt in unique_formats:
        count = (df['salary_cap_type'] == fmt).sum()
        print(f"  '{fmt}': {count} kayıt")
        
print(f"\n8. DİĞER SÜTUNLARLA İLİŞKİ ANALİZİ:")
# salary_cap_type vs salary_min/max ilişkisi
print("salary_cap_type vs salary_min/max durumu:")
cross_analysis = df.groupby('salary_cap_type')[['salary_min', 'salary_max']].agg({
    'salary_min': ['count', 'mean'],
    'salary_max': ['count', 'mean']
}).round(2)
print(cross_analysis) 