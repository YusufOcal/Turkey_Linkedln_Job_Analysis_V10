import pandas as pd
import numpy as np
import re
from collections import Counter

def analyze_recruiter_headline():
    # Dataset'i yükle
    df = pd.read_csv('final_dataset.csv')
    
    print("="*70)
    print("RECRUITER/HEADLINE SÜTUNU DETAYLI ANALİZİ")
    print("="*70)
    
    # 1. Temel İstatistikler
    print("\n1. TEMEL İSTATİSTİKLER:")
    print(f"   - Toplam satır sayısı: {len(df):,}")
    print(f"   - Benzersiz headline sayısı: {df['recruiter/headline'].nunique():,}")
    print(f"   - Boş değer sayısı: {df['recruiter/headline'].isna().sum():,}")
    print(f"   - Boş değer oranı: %{df['recruiter/headline'].isna().sum() / len(df) * 100:.2f}")
    print(f"   - Dolu değer sayısı: {df['recruiter/headline'].notna().sum():,}")
    print(f"   - Veri tipi: {df['recruiter/headline'].dtype}")
    
    # 2. Diğer recruiter sütunları ile karşılaştırma
    print("\n2. DİĞER RECRUITER SÜTUNLARI İLE KARŞILAŞTIRMA:")
    if 'recruiter/name' in df.columns:
        name_null_rate = df['recruiter/name'].isna().sum() / len(df) * 100
        headline_null_rate = df['recruiter/headline'].isna().sum() / len(df) * 100
        print(f"   - recruiter/name boş oranı: %{name_null_rate:.2f}")
        print(f"   - recruiter/headline boş oranı: %{headline_null_rate:.2f}")
        
        # İkisinin de dolu olduğu satırlar
        both_filled = df['recruiter/name'].notna() & df['recruiter/headline'].notna()
        print(f"   - Her ikisi de dolu olan satır sayısı: {both_filled.sum():,}")
        print(f"   - Her ikisi de dolu olan satır oranı: %{both_filled.sum() / len(df) * 100:.2f}")
    
    # 3. Veri tipi uyumluluğu kontrolü
    print("\n3. VERİ TİPİ UYUMLULUĞU KONTROLÜ:")
    non_null_headlines = df['recruiter/headline'].dropna()
    if len(non_null_headlines) > 0:
        # String olmayan değerleri bul
        non_string_values = []
        for idx, value in non_null_headlines.items():
            if not isinstance(value, str):
                non_string_values.append((idx, value, type(value)))
        
        if non_string_values:
            print(f"   - String olmayan {len(non_string_values)} değer bulundu:")
            for idx, val, val_type in non_string_values[:5]:  # İlk 5'ini göster
                print(f"     İndeks {idx}: {val} (tip: {val_type})")
        else:
            print("   - Tüm dolu değerler string tipinde ✓")
    
    # 4. En sık kullanılan headline'lar
    print("\n4. EN SIK KULLANILAN HEADLINE'LAR (İlk 10):")
    top_headlines = df['recruiter/headline'].value_counts().head(10)
    for headline, count in top_headlines.items():
        print(f"   - {count:3d} kez: {headline[:80]}{'...' if len(headline) > 80 else ''}")
    
    # 5. Headline uzunluk analizi
    print("\n5. HEADLINE UZUNLUK ANALİZİ:")
    if len(non_null_headlines) > 0:
        lengths = non_null_headlines.str.len()
        print(f"   - Ortalama uzunluk: {lengths.mean():.1f} karakter")
        print(f"   - Medyan uzunluk: {lengths.median():.1f} karakter")
        print(f"   - En kısa: {lengths.min()} karakter")
        print(f"   - En uzun: {lengths.max()} karakter")
        print(f"   - Standart sapma: {lengths.std():.1f}")
    
    # 6. Büyük/küçük harf tutarsızlığı analizi
    print("\n6. BÜYÜK/KÜÇÜK HARF TUTARSIZLIĞI ANALİZİ:")
    if len(non_null_headlines) > 0:
        # Normalizasyon için headline'ları küçük harfe çevir
        normalized_headlines = non_null_headlines.str.lower().str.strip()
        original_unique = df['recruiter/headline'].nunique()
        normalized_unique = normalized_headlines.nunique()
        
        print(f"   - Orijinal benzersiz sayı: {original_unique:,}")
        print(f"   - Normalize edilmiş benzersiz sayı: {normalized_unique:,}")
        print(f"   - Potansiyel birleştirilebilir: {original_unique - normalized_unique:,}")
        
        # Benzer headline örnekleri bul
        headline_groups = {}
        for headline in non_null_headlines:
            normalized = headline.lower().strip()
            if normalized not in headline_groups:
                headline_groups[normalized] = []
            headline_groups[normalized].append(headline)
        
        # Birden fazla varyasyonu olan headline'ları göster
        print("\n   Birden fazla varyasyonu olan headline örnekleri:")
        count = 0
        for normalized, variations in headline_groups.items():
            if len(variations) > 1 and count < 5:
                print(f"   - '{normalized}' için {len(set(variations))} varyasyon:")
                for var in list(set(variations))[:3]:  # İlk 3 varyasyonu göster
                    print(f"     '{var}'")
                count += 1
    
    # 7. Özel karakterler ve emoji analizi
    print("\n7. ÖZEL KARAKTER VE EMOJİ ANALİZİ:")
    if len(non_null_headlines) > 0:
        emoji_pattern = re.compile("["
                                   u"\U0001F600-\U0001F64F"  # emoticons
                                   u"\U0001F300-\U0001F5FF"  # symbols & pictographs
                                   u"\U0001F680-\U0001F6FF"  # transport & map symbols
                                   u"\U0001F1E0-\U0001F1FF"  # flags (iOS)
                                   u"\U00002702-\U000027B0"
                                   u"\U000024C2-\U0001F251"
                                   "]+", flags=re.UNICODE)
        
        emoji_count = non_null_headlines.str.contains(emoji_pattern).sum()
        special_chars = non_null_headlines.str.contains(r'[®™©@#&|]').sum()
        
        print(f"   - Emoji içeren headline sayısı: {emoji_count}")
        print(f"   - Özel karakter içeren headline sayısı: {special_chars}")
    
    # 8. İş pozisyonu/unvan analizi
    print("\n8. İŞ POZİSYONU/UNVAN ANALİZİ:")
    if len(non_null_headlines) > 0:
        # Yaygın unvan kelimelerini say
        common_titles = ['manager', 'director', 'specialist', 'recruiter', 'head', 'lead', 'senior', 'hr', 'human resources', 'talent', 'acquisition', 'ceo', 'cto', 'cfo', 'founder']
        title_counts = {}
        
        for title in common_titles:
            count = non_null_headlines.str.lower().str.contains(title).sum()
            if count > 0:
                title_counts[title] = count
        
        print("   En yaygın unvan/pozisyon kelimeleri:")
        for title, count in sorted(title_counts.items(), key=lambda x: x[1], reverse=True)[:10]:
            print(f"   - '{title}': {count} kez")
    
    # 9. Dil analizi (Türkçe/İngilizce karışımı)
    print("\n9. DİL ANALİZİ:")
    if len(non_null_headlines) > 0:
        turkish_chars = non_null_headlines.str.contains(r'[çğıöşüÇĞIİÖŞÜ]').sum()
        english_only = len(non_null_headlines) - turkish_chars
        
        print(f"   - Türkçe karakter içeren: {turkish_chars}")
        print(f"   - Sadece İngilizce: {english_only}")
        print(f"   - Türkçe oranı: %{turkish_chars / len(non_null_headlines) * 100:.2f}")
    
    return df

if __name__ == "__main__":
    df = analyze_recruiter_headline() 