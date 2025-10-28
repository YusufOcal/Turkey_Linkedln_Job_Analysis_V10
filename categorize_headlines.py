import pandas as pd
import numpy as np
import re
from collections import Counter

def analyze_and_categorize_headlines():
    """Headline'ları analiz edip kategorilendirme yap"""
    
    # Temizlenmiş dataset'i yükle
    df = pd.read_csv('final_dataset_cleaned_headlines.csv')
    
    print("="*80)
    print("RECRUITER/HEADLINE KATEGORİLENDİRME ANALİZİ")
    print("="*80)
    
    # Dolu headline'ları al
    non_null_headlines = df['recruiter/headline'].dropna()
    
    print(f"\n📊 MEVCUT DURUM:")
    print(f"   - Toplam dolu headline: {len(non_null_headlines):,}")
    print(f"   - Benzersiz headline: {non_null_headlines.nunique():,}")
    
    # 1. Mevcut headline'ları analiz et
    print(f"\n🔍 1. MEVCUT HEADLINE PATTERN'LARİ:")
    
    # En yaygın headline'ları göster
    top_headlines = non_null_headlines.value_counts().head(20)
    print(f"\n   En yaygın 20 headline:")
    for i, (headline, count) in enumerate(top_headlines.items(), 1):
        print(f"   {i:2d}. {headline[:70]:<70} ({count})")
    
    # 2. Seniority level pattern'ları tespit et
    print(f"\n🎯 2. SENİORİTY LEVEL TESPİTİ:")
    
    seniority_patterns = {
        'C-Level': ['ceo', 'cto', 'cfo', 'chro', 'chief', 'c-level'],
        'VP': ['vp', 'vice president', 'vice-president'],
        'Director': ['director', 'direktör', 'müdür'],
        'Head': ['head of', 'head', 'başkan'],
        'Manager': ['manager', 'mgr', 'müdür yardımcısı', 'müdür yard'],
        'Lead': ['lead', 'team lead', 'leading', 'lider'],
        'Senior': ['senior', 'sr.', 'sr', 'kıdemli'],
        'Junior': ['junior', 'jr.', 'jr', 'genç', 'yeni'],
        'Principal': ['principal', 'asil'],
        'Specialist': ['specialist', 'uzman', 'sorumlu'],
        'No Level': []
    }
    
    # Her headline için seniority tespit et
    seniority_counts = {}
    for level, patterns in seniority_patterns.items():
        count = 0
        for pattern in patterns:
            if pattern:  # Boş pattern'ları atla
                count += non_null_headlines.str.lower().str.contains(pattern).sum()
        seniority_counts[level] = count
    
    print(f"   Seniority level dağılımı:")
    for level, count in sorted(seniority_counts.items(), key=lambda x: x[1], reverse=True):
        if count > 0:
            print(f"   - {level}: {count} kez")
    
    # 3. Role pattern'ları tespit et
    print(f"\n🎭 3. ROLE/POZİSYON TESPİTİ:")
    
    role_patterns = {
        'Talent Acquisition': ['talent acquisition', 'talent acquisiton', 'talent acq'],
        'Recruiter': ['recruiter', 'recruitment', 'recruiting', 'headhunter'],
        'HR Business Partner': ['hr business partner', 'hrbp', 'human resources business partner', 'hr bp'],
        'HR Specialist': ['hr specialist', 'human resources specialist', 'ik uzmanı', 'insan kaynakları uzmanı'],
        'HR Generalist': ['hr generalist', 'human resources generalist', 'hr gen'],
        'HR Manager': ['hr manager', 'human resources manager', 'ik müdürü'],
        'HR Executive': ['hr executive', 'human resources executive'],
        'HR Professional': ['hr professional', 'hr pro'],
        'HR Consultant': ['hr consultant', 'consultant', 'danışman'],
        'People Operations': ['people operations', 'people ops', 'people partner'],
        'Organizational Development': ['organizational development', 'org development', 'organizasyon geliştirme'],
        'Employer Branding': ['employer branding', 'employer brand'],
        'Compensation Benefits': ['compensation', 'benefits', 'ücret', 'özlük'],
        'Learning Development': ['learning', 'development', 'training', 'eğitim'],
        'Other Professional': []  # Diğer profesyonel pozisyonlar
    }
    
    role_counts = {}
    for role, patterns in role_patterns.items():
        count = 0
        for pattern in patterns:
            if pattern:  # Boş pattern'ları atla
                count += non_null_headlines.str.lower().str.contains(pattern).sum()
        role_counts[role] = count
    
    print(f"   Role/Pozisyon dağılımı:")
    for role, count in sorted(role_counts.items(), key=lambda x: x[1], reverse=True):
        if count > 0:
            print(f"   - {role}: {count} kez")
    
    # 4. Kategorilendirme fonksiyonu oluştur
    def categorize_headline(headline):
        """Bir headline'ı kategorilendirme"""
        if pd.isna(headline):
            return 'Unknown'
        
        headline_lower = str(headline).lower()
        
        # Seniority tespit et
        detected_seniority = 'No Level'
        for level, patterns in seniority_patterns.items():
            for pattern in patterns:
                if pattern and pattern in headline_lower:
                    detected_seniority = level
                    break
            if detected_seniority != 'No Level':
                break
        
        # Role tespit et
        detected_role = 'Other Professional'
        for role, patterns in role_patterns.items():
            for pattern in patterns:
                if pattern and pattern in headline_lower:
                    detected_role = role
                    break
            if detected_role != 'Other Professional':
                break
        
        # Özel durumlar için ek kontroller
        if '--' in headline or headline.strip() == '':
            return 'Unknown'
        
        # Generic HR terimleri için
        if any(term in headline_lower for term in ['hr', 'human resources', 'insan kaynakları']):
            if detected_role == 'Other Professional':
                detected_role = 'HR Professional'
        
        # Seniority + Role kombinasyonu
        if detected_seniority == 'No Level':
            return detected_role
        else:
            return f"{detected_seniority} {detected_role}"
    
    # 5. Kategorilendirme uygula
    print(f"\n🏷️ 4. KATEGORİLENDİRME UYGULANIYOR...")
    
    # Yeni sütun oluştur
    df['recruiter_category'] = df['recruiter/headline'].apply(categorize_headline)
    
    # Kategorilendirme sonuçlarını analiz et
    category_counts = df['recruiter_category'].value_counts()
    
    print(f"\n📊 5. KATEGORİLENDİRME SONUÇLARI:")
    print(f"   - Toplam kategori sayısı: {len(category_counts)}")
    print(f"   - En yaygın 20 kategori:")
    
    for i, (category, count) in enumerate(category_counts.head(20).items(), 1):
        print(f"   {i:2d}. {category:<40} ({count:,})")
    
    # 6. Unknown ve Other kategorilerini analiz et
    print(f"\n🔍 6. UNKNOWN/OTHER KATEGORİ ANALİZİ:")
    
    unknown_count = (df['recruiter_category'] == 'Unknown').sum()
    other_count = df['recruiter_category'].str.contains('Other Professional', na=False).sum()
    
    print(f"   - Unknown kategori: {unknown_count:,} ({unknown_count/len(df)*100:.2f}%)")
    print(f"   - Other Professional kategori: {other_count:,} ({other_count/len(df)*100:.2f}%)")
    
    # Unknown olmayan örnekler
    if unknown_count > 0:
        unknown_examples = df[df['recruiter_category'] == 'Unknown']['recruiter/headline'].dropna().head(10)
        print(f"   \n   Unknown kategori örnekleri:")
        for i, example in enumerate(unknown_examples, 1):
            print(f"   {i}. '{example}'")
    
    # Other Professional örnekler
    if other_count > 0:
        other_examples = df[df['recruiter_category'].str.contains('Other Professional', na=False)]['recruiter/headline'].dropna().head(10)
        print(f"   \n   Other Professional kategori örnekleri:")
        for i, example in enumerate(other_examples, 1):
            print(f"   {i}. '{example}'")
    
    # 7. Kategori temizliği ve optimizasyonu
    print(f"\n🧹 7. KATEGORİ TEMİZLİĞİ:")
    
    # Fazla tekrarlı ve gereksiz kategorileri temizle
    def clean_category(category):
        """Kategori isimlerini temizle ve optimize et"""
        if pd.isna(category):
            return 'Unknown'
        
        category = str(category).strip()
        
        # Çift seniority level'ları temizle
        category = re.sub(r'(Senior|Lead|Manager|Director)\s+(Senior|Lead|Manager|Director)', r'\1', category)
        
        # Fazla boşlukları temizle
        category = re.sub(r'\s+', ' ', category)
        
        # Yaygın düzeltmeler
        replacements = {
            'No Level Other Professional': 'Professional',
            'No Level HR Professional': 'HR Professional',
            'Specialist HR Specialist': 'HR Specialist',
            'Manager HR Manager': 'HR Manager',
            'Senior Senior': 'Senior',
            'Lead Lead': 'Lead'
        }
        
        for old, new in replacements.items():
            if old in category:
                category = category.replace(old, new)
        
        return category.strip()
    
    # Kategori temizliği uygula
    df['recruiter_category'] = df['recruiter_category'].apply(clean_category)
    
    # Final kategori dağılımı
    final_category_counts = df['recruiter_category'].value_counts()
    
    print(f"   - Temizlik sonrası toplam kategori sayısı: {len(final_category_counts)}")
    print(f"   - En yaygın 15 final kategori:")
    
    for i, (category, count) in enumerate(final_category_counts.head(15).items(), 1):
        print(f"   {i:2d}. {category:<35} ({count:,})")
    
    # 8. Orijinal sütunu sil
    print(f"\n🗑️ 8. ORİJİNAL SÜTUN SİLİNİYOR:")
    
    original_columns = len(df.columns)
    df = df.drop('recruiter/headline', axis=1)
    
    print(f"   - 'recruiter/headline' sütunu silindi")
    print(f"   - Sütun sayısı: {original_columns} → {len(df.columns)}")
    
    # 9. Final dataset'i kaydet
    print(f"\n💾 9. DATASET KAYDEDİLİYOR:")
    
    output_filename = 'final_dataset_categorized.csv'
    df.to_csv(output_filename, index=False)
    
    print(f"   ✅ Dataset '{output_filename}' olarak kaydedildi")
    print(f"   - Toplam satır: {len(df):,}")
    print(f"   - Toplam sütun: {len(df.columns)}")
    print(f"   - Yeni sütun: 'recruiter_category'")
    
    # 10. Özet istatistikler
    print(f"\n📈 10. ÖZET İSTATİSTİKLER:")
    
    total_with_headlines = df['recruiter_category'] != 'Unknown'
    categorized_count = total_with_headlines.sum()
    
    print(f"   - Başarılı kategorilendirme oranı: %{categorized_count/len(df)*100:.2f}")
    print(f"   - Unknown oranı: %{(len(df)-categorized_count)/len(df)*100:.2f}")
    print(f"   - En yaygın kategori: '{final_category_counts.index[0]}' ({final_category_counts.iloc[0]:,})")
    
    return df, final_category_counts

if __name__ == "__main__":
    df_final, categories = analyze_and_categorize_headlines() 