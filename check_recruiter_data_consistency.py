import pandas as pd
import numpy as np

def check_recruiter_data_consistency():
    """
    Check data consistency between recruiter name, profile URL and profile picture URL
    """
    
    print("=" * 80)
    print("RECRUITER DATA CONSISTENCY CHECK")
    print("=" * 80)
    
    # Load dataset
    df = pd.read_csv('dataset_primaryInsight_transformed.csv')
    
    print(f"📊 DATASET: {df.shape[0]:,} records")
    
    # Check columns
    name_col = 'recruiter/name'
    profile_col = 'recruiter/profileUrl' 
    picture_col = 'recruiter/profilePictureUrl'
    
    # Basic stats
    name_exists = df[name_col].notna()
    profile_exists = df[profile_col].notna()
    picture_exists = df[picture_col].notna()
    
    print(f"\n📈 BASIC STATISTICS:")
    print(f"   Recruiter names: {name_exists.sum():,} ({name_exists.sum()/len(df)*100:.1f}%)")
    print(f"   Profile URLs: {profile_exists.sum():,} ({profile_exists.sum()/len(df)*100:.1f}%)")
    print(f"   Picture URLs: {picture_exists.sum():,} ({picture_exists.sum()/len(df)*100:.1f}%)")
    
    # Detailed consistency matrix
    print(f"\n🔍 DETAILED CONSISTENCY MATRIX:")
    print("=" * 50)
    
    # All combinations
    name_profile_picture = name_exists & profile_exists & picture_exists
    name_profile_no_picture = name_exists & profile_exists & ~picture_exists  
    name_no_profile_picture = name_exists & ~profile_exists & picture_exists
    name_no_profile_no_picture = name_exists & ~profile_exists & ~picture_exists
    no_name_profile_picture = ~name_exists & profile_exists & picture_exists
    no_name_profile_no_picture = ~name_exists & profile_exists & ~picture_exists
    no_name_no_profile_picture = ~name_exists & ~profile_exists & picture_exists
    no_name_no_profile_no_picture = ~name_exists & ~profile_exists & ~picture_exists
    
    print(f"1. Name + Profile + Picture: {name_profile_picture.sum():,} ({name_profile_picture.sum()/len(df)*100:.1f}%)")
    print(f"2. Name + Profile + NO Picture: {name_profile_no_picture.sum():,} ({name_profile_no_picture.sum()/len(df)*100:.1f}%)")
    print(f"3. Name + NO Profile + Picture: {name_no_profile_picture.sum():,} ({name_no_profile_picture.sum()/len(df)*100:.1f}%)")
    print(f"4. Name + NO Profile + NO Picture: {name_no_profile_no_picture.sum():,} ({name_no_profile_no_picture.sum()/len(df)*100:.1f}%)")
    print(f"5. NO Name + Profile + Picture: {no_name_profile_picture.sum():,} ({no_name_profile_picture.sum()/len(df)*100:.1f}%)")
    print(f"6. NO Name + Profile + NO Picture: {no_name_profile_no_picture.sum():,} ({no_name_profile_no_picture.sum()/len(df)*100:.1f}%)")
    print(f"7. NO Name + NO Profile + Picture: {no_name_no_profile_picture.sum():,} ({no_name_no_profile_picture.sum()/len(df)*100:.1f}%)")
    print(f"8. NO Name + NO Profile + NO Picture: {no_name_no_profile_no_picture.sum():,} ({no_name_no_profile_no_picture.sum()/len(df)*100:.1f}%)")
    
    # Specific answers to the question
    print(f"\n❓ SORUYA ÖZEL CEVAPLAR:")
    print("=" * 30)
    
    # İsmi olup profile URL'i olmayan
    name_but_no_profile = name_exists & ~profile_exists
    print(f"📛 İsmi var ama Profile URL YOK: {name_but_no_profile.sum():,} kayıt")
    
    # İsmi olup profil fotoğrafı olmayan  
    name_but_no_picture = name_exists & ~picture_exists
    print(f"📷 İsmi var ama Profil Fotoğrafı YOK: {name_but_no_picture.sum():,} kayıt")
    
    # İsmi olup her ikisi de olmayan
    name_but_no_urls = name_exists & ~profile_exists & ~picture_exists
    print(f"🚫 İsmi var ama HİÇBİR URL YOK: {name_but_no_urls.sum():,} kayıt")
    
    if name_but_no_profile.sum() > 0:
        print(f"\n⚠️ DATA INCONSISTENCY DETECTED!")
        print(f"   {name_but_no_profile.sum()} recruiter'ın ismi var ama profile URL'i yok!")
        
        # Show sample names
        sample_names = df[name_but_no_profile][name_col].head(5)
        print(f"\n   Örnek isimler:")
        for i, name in enumerate(sample_names, 1):
            print(f"     {i}. {name}")
    else:
        print(f"\n✅ PERFECT CONSISTENCY: Tüm isimlerin profile URL'i var!")
    
    if name_but_no_picture.sum() > 0:
        print(f"\n📸 PROFIL FOTOĞRAFI EKSİKLİĞİ:")
        print(f"   {name_but_no_picture.sum()} recruiter'ın ismi ve profile URL'i var ama fotoğrafı yok")
        
        # Bu normal bir durum mu kontrol et
        picture_completion_rate = picture_exists.sum() / name_exists.sum() * 100
        print(f"   Profil fotoğrafı tamamlanma oranı: {picture_completion_rate:.1f}%")
        
        if picture_completion_rate > 90:
            print(f"   ✅ NORMAL: Yüksek tamamlanma oranı")
        elif picture_completion_rate > 70:
            print(f"   🟡 ORTA: Kabul edilebilir seviye")
        else:
            print(f"   🔴 DÜŞÜK: Fotoğraf verisi eksik")
            
        # Sample names without pictures
        sample_no_pics = df[name_but_no_picture][name_col].head(5)
        print(f"\n   Fotoğrafı olmayan örnek isimler:")
        for i, name in enumerate(sample_no_pics, 1):
            print(f"     {i}. {name}")
    
    # LinkedIn ecosystem logic check
    print(f"\n🔗 LINKEDIN ECOSYSTEM LOGIC:")
    print("=" * 35)
    
    # Profile URL varsa picture URL da olmalı (LinkedIn'in normal davranışı)
    profile_but_no_picture = profile_exists & ~picture_exists
    print(f"Profile URL var ama Picture URL yok: {profile_but_no_picture.sum():,} kayıt")
    
    if profile_but_no_picture.sum() > 0:
        completion_rate = picture_exists.sum() / profile_exists.sum() * 100
        print(f"Picture URL tamamlanma oranı: {completion_rate:.1f}% (profile URL'lerin)")
        
        if completion_rate < 80:
            print(f"⚠️ LinkedIn data collection eksikliği olabilir")
        else:
            print(f"✅ Normal: Bazı recruiter'lar fotoğraf kullanmıyor olabilir")
    
    # Inverse logic check (should never happen)
    picture_but_no_profile = picture_exists & ~profile_exists
    print(f"Picture URL var ama Profile URL yok: {picture_but_no_profile.sum():,} kayıt")
    
    if picture_but_no_profile.sum() > 0:
        print(f"🚨 CRITICAL ERROR: LinkedIn mantığına aykırı durum!")
    else:
        print(f"✅ LOGICAL: Picture URL'ler profile URL'den türetilmiş")
    
    # Summary recommendations
    print(f"\n📋 ÖZET VE ÖNERİLER:")
    print("=" * 25)
    
    total_recruiters = name_exists.sum()
    complete_profiles = name_profile_picture.sum()
    partial_profiles = name_profile_no_picture.sum()
    
    print(f"Toplam recruiter: {total_recruiters:,}")
    print(f"Tam profilli: {complete_profiles:,} ({complete_profiles/total_recruiters*100:.1f}%)")
    print(f"Kısmi profilli: {partial_profiles:,} ({partial_profiles/total_recruiters*100:.1f}%)")
    
    if name_but_no_profile.sum() == 0:
        print(f"\n✅ DATA QUALITY: Mükemmel - tüm isimlerin URL'i var")
    else:
        print(f"\n⚠️ DATA QUALITY: {name_but_no_profile.sum()} eksik URL tespit edildi")
    
    if picture_completion_rate > 85:
        print(f"✅ PICTURE QUALITY: İyi - %{picture_completion_rate:.1f} tamamlanma")
    else:
        print(f"🟡 PICTURE QUALITY: Geliştirilebilir - %{picture_completion_rate:.1f} tamamlanma")
    
    return df

if __name__ == "__main__":
    check_recruiter_data_consistency() 