import pandas as pd
import numpy as np
import re

def clean_headline_column():
    """Recruiter/headline sütununu temizle"""
    
    # Dataset'i yükle
    df = pd.read_csv('final_dataset.csv')
    
    print("="*70)
    print("RECRUITER/HEADLINE SÜTUNU TEMİZLİK İŞLEMİ")
    print("="*70)
    
    # Orijinal durumu kaydet
    original_headlines = df['recruiter/headline'].copy()
    
    print(f"\n🔍 ORİJİNAL DURUM:")
    print(f"   - Toplam satır: {len(df):,}")
    print(f"   - Dolu headline: {df['recruiter/headline'].notna().sum():,}")
    print(f"   - Boş headline: {df['recruiter/headline'].isna().sum():,}")
    print(f"   - Benzersiz headline: {df['recruiter/headline'].nunique():,}")
    
    # 1. White space temizliği
    print(f"\n🧹 1. WHITE SPACE TEMİZLİĞİ:")
    
    # Başlangıç ve sondaki boşlukları temizle
    df['recruiter/headline'] = df['recruiter/headline'].str.strip()
    
    # Birden fazla boşluğu tek boşluğa çevir
    df['recruiter/headline'] = df['recruiter/headline'].str.replace(r'\s+', ' ', regex=True)
    
    # Tab, newline vb. karakterleri temizle
    df['recruiter/headline'] = df['recruiter/headline'].str.replace(r'[\t\n\r\f\v]', ' ', regex=True)
    
    # Tekrar normalize et
    df['recruiter/headline'] = df['recruiter/headline'].str.strip()
    
    print(f"   ✅ White space temizliği tamamlandı")
    
    # 2. Emoji temizliği
    print(f"\n🚫 2. EMOJİ TEMİZLİĞİ:")
    
    # Emoji pattern'i tanımla
    emoji_pattern = re.compile("["
                               u"\U0001F600-\U0001F64F"  # emoticons
                               u"\U0001F300-\U0001F5FF"  # symbols & pictographs
                               u"\U0001F680-\U0001F6FF"  # transport & map symbols
                               u"\U0001F1E0-\U0001F1FF"  # flags (iOS)
                               u"\U00002702-\U000027B0"
                               u"\U000024C2-\U0001F251"
                               u"\U0001F900-\U0001F9FF"  # Supplemental Symbols and Pictographs
                               u"\U0001FA70-\U0001FAFF"  # Symbols and Pictographs Extended-A
                               "]+", flags=re.UNICODE)
    
    # Emoji sayısını say
    emoji_count_before = df['recruiter/headline'].str.contains(emoji_pattern, na=False).sum()
    
    # Emojileri temizle
    df['recruiter/headline'] = df['recruiter/headline'].str.replace(emoji_pattern, '', regex=True)
    
    # Fazla boşlukları tekrar temizle
    df['recruiter/headline'] = df['recruiter/headline'].str.replace(r'\s+', ' ', regex=True)
    df['recruiter/headline'] = df['recruiter/headline'].str.strip()
    
    emoji_count_after = df['recruiter/headline'].str.contains(emoji_pattern, na=False).sum()
    
    print(f"   - Emoji içeren headline (öncesi): {emoji_count_before}")
    print(f"   - Emoji içeren headline (sonrası): {emoji_count_after}")
    print(f"   ✅ Emoji temizliği tamamlandı")
    
    # 3. Özel karakter temizliği
    print(f"\n🔧 3. ÖZEL KARAKTER TEMİZLİĞİ:")
    
    # Özel karakterleri say (öncesi)
    special_chars_before = df['recruiter/headline'].str.contains(r'[®™©@#&|•◊→←↑↓]', na=False).sum()
    
    # Özel karakterleri temizle/normalize et
    # Yaygın özel karakterleri normalize et
    replacements = {
        '®': '',
        '™': '',
        '©': '',
        '•': '-',
        '◊': '-',
        '→': '-',
        '←': '-',
        '↑': '',
        '↓': '',
        '|': ' | ',  # Pipe karakterini korunabilir halde bırak
        '&': ' & ',  # Ampersand karakterini korunabilir halde bırak
        '@': ' at ',  # @ karakterini "at" ile değiştir
        '#': '',     # Hashtag'leri kaldır
    }
    
    for old_char, new_char in replacements.items():
        df['recruiter/headline'] = df['recruiter/headline'].str.replace(old_char, new_char)
    
    # Fazla boşlukları tekrar temizle
    df['recruiter/headline'] = df['recruiter/headline'].str.replace(r'\s+', ' ', regex=True)
    df['recruiter/headline'] = df['recruiter/headline'].str.strip()
    
    # Özel karakterleri say (sonrası)
    special_chars_after = df['recruiter/headline'].str.contains(r'[®™©#•◊→←↑↓]', na=False).sum()
    
    print(f"   - Özel karakter içeren headline (öncesi): {special_chars_before}")
    print(f"   - Özel karakter içeren headline (sonrası): {special_chars_after}")
    print(f"   ✅ Özel karakter temizliği tamamlandı")
    
    # 4. Boş string'leri NaN'a çevir
    print(f"\n🔄 4. BOŞ STRING TEMİZLİĞİ:")
    
    # Sadece boşluk içeren veya boş olan string'leri NaN yap
    empty_mask = (df['recruiter/headline'].str.strip() == '') | (df['recruiter/headline'].str.strip().isna())
    empty_count = empty_mask.sum()
    
    df.loc[empty_mask, 'recruiter/headline'] = np.nan
    
    print(f"   - Boş string'e çevrilmiş satır sayısı: {empty_count}")
    
    # 5. Final durum raporu
    print(f"\n📊 TEMİZLİK SONRASI DURUM:")
    print(f"   - Toplam satır: {len(df):,}")
    print(f"   - Dolu headline: {df['recruiter/headline'].notna().sum():,}")
    print(f"   - Boş headline: {df['recruiter/headline'].isna().sum():,}")
    print(f"   - Benzersiz headline: {df['recruiter/headline'].nunique():,}")
    
    # Değişiklik örnekleri göster
    print(f"\n📝 DEĞİŞİKLİK ÖRNEKLERİ:")
    
    changed_indices = []
    non_null_original = original_headlines.notna()
    non_null_current = df['recruiter/headline'].notna()
    
    for idx in range(len(df)):
        if non_null_original.iloc[idx] and non_null_current.iloc[idx]:
            if str(original_headlines.iloc[idx]) != str(df['recruiter/headline'].iloc[idx]):
                changed_indices.append(idx)
        if len(changed_indices) >= 10:  # İlk 10 değişikliği göster
            break
    
    for i, idx in enumerate(changed_indices[:5]):
        print(f"   {i+1}. Önce: '{original_headlines.iloc[idx]}'")
        print(f"      Sonra: '{df['recruiter/headline'].iloc[idx]}'")
        print()
    
    # Temizlenmiş dosyayı kaydet
    df.to_csv('final_dataset_cleaned_headlines.csv', index=False)
    print(f"✅ Temizlenmiş dataset 'final_dataset_cleaned_headlines.csv' olarak kaydedildi.")
    
    return df, original_headlines

if __name__ == "__main__":
    df_cleaned, original = clean_headline_column() 