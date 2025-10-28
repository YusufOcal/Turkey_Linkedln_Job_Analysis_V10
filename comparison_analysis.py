import pandas as pd
import numpy as np
from difflib import SequenceMatcher

def similarity(a, b):
    """İki string arasındaki benzerlik oranını hesapla"""
    return SequenceMatcher(None, a, b).ratio()

def analyze_column_similarities():
    df = pd.read_csv('final_dataset.csv')
    
    print("="*70)
    print("RECRUITER/HEADLINE SÜTUNU BENZERLIK ANALİZİ")
    print("="*70)
    
    # 1. İş ilanı title'ları ile karşılaştırma
    print("\n1. İŞ İLANI TITLE SUTUNLARI İLE KARŞILAŞTIRMA:")
    
    # Title ve standardizedTitle ile karşılaştır
    non_null_headlines = df['recruiter/headline'].dropna()
    non_null_titles = df['title'].dropna()
    non_null_std_titles = df['standardizedTitle'].dropna()
    
    print(f"   - recruiter/headline dolu sayısı: {len(non_null_headlines):,}")
    print(f"   - title dolu sayısı: {len(non_null_titles):,}")
    print(f"   - standardizedTitle dolu sayısı: {len(non_null_std_titles):,}")
    
    # Headline'da iş unvanı gibi görünen içerikler var mı?
    job_keywords = ['software engineer', 'data scientist', 'product manager', 
                   'business analyst', 'project manager', 'marketing manager',
                   'sales representative', 'accountant', 'developer', 'designer']
    
    headline_job_mentions = 0
    for keyword in job_keywords:
        count = non_null_headlines.str.lower().str.contains(keyword).sum()
        if count > 0:
            headline_job_mentions += count
            print(f"   - '{keyword}' headline'da {count} kez geçiyor")
    
    print(f"   - Toplam iş unvanı benzeri mention: {headline_job_mentions}")
    
    # 2. Company bilgileri ile karşılaştırma
    print("\n2. COMPANY BİLGİLERİ İLE KARŞILAŞTIRMA:")
    
    # CompanyName sütunu ile karşılaştır
    non_null_company_names = df['companyName'].dropna()
    print(f"   - companyName dolu sayısı: {len(non_null_company_names):,}")
    
    # Headline'da şirket ismi geçen durumlar
    company_mentions_in_headline = 0
    if len(non_null_company_names) > 0 and len(non_null_headlines) > 0:
        # En yaygın şirket isimlerini al
        top_companies = non_null_company_names.value_counts().head(20)
        
        for company, count in top_companies.items():
            if pd.notna(company) and len(str(company)) > 3:
                headline_mentions = non_null_headlines.str.lower().str.contains(str(company).lower()).sum()
                if headline_mentions > 0:
                    company_mentions_in_headline += headline_mentions
                    print(f"   - '{company}' headline'da {headline_mentions} kez geçiyor")
    
    print(f"   - Toplam şirket ismi mention: {company_mentions_in_headline}")
    
    # 3. Recruiter sütunları arası tutarlılık
    print("\n3. RECRUITER SÜTUNLARI ARASI TUTARLILIK:")
    
    # recruiter/name ile recruiter/headline arasındaki ilişki
    both_filled_mask = df['recruiter/name'].notna() & df['recruiter/headline'].notna()
    both_filled_df = df[both_filled_mask]
    
    if len(both_filled_df) > 0:
        print(f"   - Her iki sütun da dolu olan satır sayısı: {len(both_filled_df):,}")
        
        # İsim ve headline arasında örtüşen kelimeler
        similar_content = 0
        for idx, row in both_filled_df.head(1000).iterrows():  # İlk 1000'ini kontrol et
            name = str(row['recruiter/name']).lower()
            headline = str(row['recruiter/headline']).lower()
            
            name_words = set(name.split())
            headline_words = set(headline.split())
            
            common_words = name_words.intersection(headline_words)
            if len(common_words) > 0:
                similar_content += 1
        
        print(f"   - Ortak kelime içeren satır sayısı: {similar_content} / 1000")
    
    # 4. Recruiter eğitim bilgileri analizi
    print("\n4. RECRUITER EĞİTİM BİLGİLERİ ANALİZİ:")
    
    education_cols = ['recruiterHasMasterDegree', 'recruiterHasPhD', 'recruiterHasMBA', 'recruiterHasBachelor']
    
    for col in education_cols:
        if col in df.columns:
            true_count = (df[col] == True).sum()
            print(f"   - {col}: {true_count:,} kişi")
    
    # Headline'da eğitim bilgisi geçen durumlar
    education_keywords = ['mba', 'phd', 'master', 'bachelor', 'university', 'graduate', 'degree']
    education_mentions = 0
    
    for keyword in education_keywords:
        count = non_null_headlines.str.lower().str.contains(keyword).sum()
        if count > 0:
            education_mentions += count
            print(f"   - '{keyword}' headline'da {count} kez geçiyor")
    
    # 5. Veri çoğullaştırma kontrolü
    print("\n5. VERİ ÇOĞULLAŞTIRMA KONTROLÜ:")
    
    # Aynı headline'a sahip farklı recruiter'lar
    headline_recruiter_counts = df.groupby('recruiter/headline')['recruiter/name'].nunique()
    multiple_recruiters = headline_recruiter_counts[headline_recruiter_counts > 1]
    
    if len(multiple_recruiters) > 0:
        print(f"   - Aynı headline'ı kullanan farklı recruiter sayısı: {len(multiple_recruiters)}")
        print("   - En yaygın paylaşılan headline'lar:")
        top_shared = multiple_recruiters.sort_values(ascending=False).head(5)
        for headline, recruiter_count in top_shared.items():
            print(f"     '{headline[:60]}...' - {recruiter_count} farklı recruiter")
    else:
        print("   - Her headline benzersiz bir recruiter'a ait ✓")
    
    # 6. İş fonksiyonu analizi
    print("\n6. İŞ FONKSİYONU ANALİZİ:")
    
    if 'job_functions_combined' in df.columns:
        job_functions = df['job_functions_combined'].dropna()
        print(f"   - job_functions_combined dolu sayısı: {len(job_functions):,}")
        
        # Headline'da geçen iş fonksiyonları
        function_keywords = ['hr', 'human resources', 'talent', 'recruiting', 'recruitment']
        
        for keyword in function_keywords:
            headline_count = non_null_headlines.str.lower().str.contains(keyword).sum()
            function_count = job_functions.str.lower().str.contains(keyword).sum()
            print(f"   - '{keyword}': headline'da {headline_count}, job_functions'da {function_count}")

if __name__ == "__main__":
    analyze_column_similarities() 