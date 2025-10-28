import pandas as pd
import numpy as np

def analyze_duplicate_headlines():
    """Temizlenmiş dataset üzerinde duplicate headline analizi"""
    
    # Temizlenmiş dataset'i yükle
    df = pd.read_csv('final_dataset_cleaned_headlines.csv')
    
    print("="*80)
    print("VERİ ÇOĞULLAŞTIRMA SORUNU DETAYLI ANALİZ")
    print("="*80)
    
    print(f"\n📊 GENEL BİLGİLER:")
    print(f"   - Toplam satır sayısı: {len(df):,}")
    print(f"   - Dolu headline sayısı: {df['recruiter/headline'].notna().sum():,}")
    print(f"   - Benzersiz headline sayısı: {df['recruiter/headline'].nunique():,}")
    
    # 1. Aynı headline'ı kullanan farklı recruiter'ları bul
    print(f"\n🔍 1. AYNI HEADLINE KULLANAN FARKLI RECRUITER'LAR:")
    
    # Headline ve recruiter/name kombinasyonunu analiz et
    headline_recruiter_groups = df.groupby('recruiter/headline').agg({
        'recruiter/name': ['count', 'nunique', 'unique'],
        'companyName': ['nunique', 'unique'],
        'posterId': ['nunique', 'unique'],
        'id': 'count'
    }).reset_index()
    
    # Sütun isimlerini düzelt
    headline_recruiter_groups.columns = ['headline', 'recruiter_count', 'unique_recruiters', 'recruiter_names', 
                                        'unique_companies', 'company_names', 'unique_poster_ids', 'poster_ids', 'job_count']
    
    # Birden fazla recruiter tarafından kullanılan headline'ları filtrele
    multiple_recruiters = headline_recruiter_groups[headline_recruiter_groups['unique_recruiters'] > 1].copy()
    multiple_recruiters = multiple_recruiters.sort_values('unique_recruiters', ascending=False)
    
    print(f"   - Birden fazla recruiter tarafından kullanılan headline sayısı: {len(multiple_recruiters)}")
    print(f"   - En fazla paylaşılan headline: {multiple_recruiters.iloc[0]['unique_recruiters']} farklı recruiter")
    
    # 2. Detaylı duplicate analizi
    print(f"\n🔎 2. DETAYLI DUPLICATE ANALİZİ:")
    
    if len(multiple_recruiters) > 0:
        print(f"\n   En yaygın paylaşılan headline'lar:")
        
        for idx, row in multiple_recruiters.head(10).iterrows():
            headline = row['headline']
            recruiter_count = row['unique_recruiters']
            company_count = row['unique_companies']
            job_count = row['job_count']
            
            print(f"\n   📌 HEADLINE: '{headline}'")
            print(f"      - Farklı recruiter sayısı: {recruiter_count}")
            print(f"      - Farklı şirket sayısı: {company_count}")
            print(f"      - Toplam iş ilanı sayısı: {job_count}")
            
            # Bu headline'ı kullanan recruiter'ları detaylı analiz et
            headline_data = df[df['recruiter/headline'] == headline]
            
            # Recruiter isimleri
            unique_recruiters = headline_data['recruiter/name'].dropna().unique()
            print(f"      - Recruiter isimleri:")
            for i, recruiter in enumerate(unique_recruiters[:5]):  # İlk 5'ini göster
                print(f"        {i+1}. {recruiter}")
            if len(unique_recruiters) > 5:
                print(f"        ... ve {len(unique_recruiters)-5} tane daha")
            
            # Şirket isimleri
            unique_companies = headline_data['companyName'].dropna().unique()
            print(f"      - Şirket isimleri:")
            for i, company in enumerate(unique_companies[:5]):  # İlk 5'ini göster
                print(f"        {i+1}. {company}")
            if len(unique_companies) > 5:
                print(f"        ... ve {len(unique_companies)-5} tane daha")
            
            # Poster ID'leri
            unique_posters = headline_data['posterId'].dropna().unique()
            print(f"      - Benzersiz poster ID sayısı: {len(unique_posters)}")
            
            print(f"      " + "-"*60)
    
    # 3. Gerçek duplicate'lar vs. legitimate sharing
    print(f"\n🕵️ 3. GERÇEK DUPLICATE vs. LEGİTİMATE SHARİNG ANALİZİ:")
    
    true_duplicates = []
    legitimate_sharing = []
    
    for idx, row in multiple_recruiters.head(20).iterrows():  # İlk 20'sini analiz et
        headline = row['headline']
        headline_data = df[df['recruiter/headline'] == headline]
        
        # Aynı recruiter name + company name kombinasyonları say
        recruiter_company_combos = headline_data.groupby(['recruiter/name', 'companyName']).size().reset_index(name='count')
        
        # Aynı poster ID'yi say
        poster_counts = headline_data['posterId'].value_counts()
        
        # Aynı recruiter/name'i say
        name_counts = headline_data['recruiter/name'].value_counts()
        
        # Analiz kriterleri
        has_duplicate_posters = (poster_counts > 1).any()
        has_duplicate_names = (name_counts > 1).any()
        company_diversity = row['unique_companies']
        recruiter_diversity = row['unique_recruiters']
        
        analysis_result = {
            'headline': headline,
            'unique_recruiters': recruiter_diversity,
            'unique_companies': company_diversity,
            'has_duplicate_posters': has_duplicate_posters,
            'has_duplicate_names': has_duplicate_names,
            'max_poster_usage': poster_counts.max(),
            'max_name_usage': name_counts.max(),
            'total_jobs': row['job_count']
        }
        
        # Duplicate olma kriterleri
        if has_duplicate_posters or has_duplicate_names or company_diversity == 1:
            true_duplicates.append(analysis_result)
        else:
            legitimate_sharing.append(analysis_result)
    
    print(f"   📊 ANALİZ SONUÇLARI:")
    print(f"   - Gerçek duplicate olarak değerlendirilen: {len(true_duplicates)}")
    print(f"   - Legitimate sharing olarak değerlendirilen: {len(legitimate_sharing)}")
    
    # 4. Gerçek duplicate'ları detaylı göster
    if true_duplicates:
        print(f"\n❌ 4. GERÇEK DUPLICATE'LAR:")
        for i, dup in enumerate(true_duplicates[:5]):
            print(f"\n   {i+1}. HEADLINE: '{dup['headline']}'")
            print(f"      - Aynı poster ID kullanımı: {dup['has_duplicate_posters']}")
            print(f"      - Aynı isim kullanımı: {dup['has_duplicate_names']}")
            print(f"      - Maksimum poster kullanım sayısı: {dup['max_poster_usage']}")
            print(f"      - Maksimum isim kullanım sayısı: {dup['max_name_usage']}")
            print(f"      - Şirket çeşitliliği: {dup['unique_companies']}")
            print(f"      - Toplam iş ilanı: {dup['total_jobs']}")
    
    # 5. Legitimate sharing örnekleri
    if legitimate_sharing:
        print(f"\n✅ 5. LEGİTİMATE SHARİNG ÖRNEKLERİ:")
        for i, leg in enumerate(legitimate_sharing[:3]):
            print(f"\n   {i+1}. HEADLINE: '{leg['headline']}'")
            print(f"      - Farklı recruiter sayısı: {leg['unique_recruiters']}")
            print(f"      - Farklı şirket sayısı: {leg['unique_companies']}")
            print(f"      - Toplam iş ilanı: {leg['total_jobs']}")
            print(f"      -> Bu headline farklı şirketlerdeki farklı recruiter'lar tarafından kullanılıyor")
    
    # 6. Öneriler
    print(f"\n💡 6. ÖNERİLER:")
    print(f"   🔧 DUPLICATE TEMİZLİK ÖNERİLERİ:")
    print(f"   - Aynı poster ID ile birden fazla kez kullanılan headline'ları birleştir")
    print(f"   - Aynı recruiter name ile birden fazla kez kullanılan headline'ları kontrol et")
    print(f"   - Aynı şirketten gelen aynı headline'ları birleştir")
    
    print(f"\n   📊 VERİ KALİTESİ ÖNERİLERİ:")
    print(f"   - Generic headline'ları ('--', 'HR', 'Recruiter' gibi) daha spesifik hale getir")
    print(f"   - Headline + recruiter_id kombinasyonu ile unique identifier oluştur")
    print(f"   - Şirket bazlı headline standardizasyonu yap")
    
    # 7. İstatistiksel özet
    print(f"\n📈 7. İSTATİSTİKSEL ÖZET:")
    
    # Poster ID bazlı duplicate analizi
    poster_headline_counts = df.groupby('posterId')['recruiter/headline'].nunique()
    multiple_headlines_per_poster = (poster_headline_counts > 1).sum()
    
    print(f"   - Birden fazla headline kullanan poster sayısı: {multiple_headlines_per_poster}")
    print(f"   - Ortalama headline/poster oranı: {poster_headline_counts.mean():.2f}")
    
    # Recruiter name bazlı analiz
    name_headline_counts = df.groupby('recruiter/name')['recruiter/headline'].nunique()
    multiple_headlines_per_name = (name_headline_counts > 1).sum()
    
    print(f"   - Birden fazla headline kullanan recruiter name sayısı: {multiple_headlines_per_name}")
    print(f"   - Ortalama headline/recruiter name oranı: {name_headline_counts.mean():.2f}")
    
    return df, true_duplicates, legitimate_sharing

if __name__ == "__main__":
    df_clean, duplicates, legitimate = analyze_duplicate_headlines() 