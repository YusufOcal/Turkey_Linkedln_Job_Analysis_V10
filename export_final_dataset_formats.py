import pandas as pd
import json
import os
from pathlib import Path

def export_final_dataset():
    """
    Final dataset'i farklı formatlarda export eden fonksiyon
    """
    
    print("🚀 FINAL DATASET EXPORT İŞLEMİ BAŞLADI")
    print("=" * 60)
    
    # Son dataset dosyasını yükle
    input_file = 'dataset_profile_urls_consolidated.csv'
    
    try:
        print(f"📂 Dataset yükleniyor: {input_file}")
        df = pd.read_csv(input_file)
        print(f"✅ Dataset başarıyla yüklendi!")
        print(f"   📊 Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
        print(f"   💾 Memory Usage: {df.memory_usage(deep=True).sum() / 1024 / 1024:.2f} MB")
        print()
        
        # Dosya boyutları için tracking
        exported_files = {}
        
        # 1. CSV Export (final_dataset.csv)
        print("1️⃣ CSV Format Export...")
        csv_file = 'final_dataset.csv'
        df.to_csv(csv_file, index=False)
        csv_size = os.path.getsize(csv_file) / (1024 * 1024)
        exported_files['CSV'] = {'file': csv_file, 'size_mb': csv_size}
        print(f"   ✅ CSV export tamamlandı: {csv_file} ({csv_size:.2f} MB)")
        
        # 2. JSON Export (final_dataset.json)
        print("2️⃣ JSON Format Export...")
        json_file = 'final_dataset.json'
        df.to_json(json_file, orient='records', indent=2, force_ascii=False)
        json_size = os.path.getsize(json_file) / (1024 * 1024)
        exported_files['JSON'] = {'file': json_file, 'size_mb': json_size}
        print(f"   ✅ JSON export tamamlandı: {json_file} ({json_size:.2f} MB)")
        
        # 3. Excel Export (final_dataset.xlsx)
        print("3️⃣ Excel (XLSX) Format Export...")
        xlsx_file = 'final_dataset.xlsx'
        with pd.ExcelWriter(xlsx_file, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Final_Dataset', index=False)
        xlsx_size = os.path.getsize(xlsx_file) / (1024 * 1024)
        exported_files['XLSX'] = {'file': xlsx_file, 'size_mb': xlsx_size}
        print(f"   ✅ Excel export tamamlandı: {xlsx_file} ({xlsx_size:.2f} MB)")
        
        # 4. Parquet Export (final_dataset.parquet)
        print("4️⃣ Parquet Format Export...")
        parquet_file = 'final_dataset.parquet'
        df.to_parquet(parquet_file, index=False, compression='snappy')
        parquet_size = os.path.getsize(parquet_file) / (1024 * 1024)
        exported_files['Parquet'] = {'file': parquet_file, 'size_mb': parquet_size}
        print(f"   ✅ Parquet export tamamlandı: {parquet_file} ({parquet_size:.2f} MB)")
        
        print()
        print("📊 EXPORT SUMMARY & FILE SIZE COMPARISON")
        print("=" * 60)
        
        # Dosya boyutu karşılaştırması
        formats = ['CSV', 'JSON', 'XLSX', 'Parquet']
        sizes = [exported_files[fmt]['size_mb'] for fmt in formats]
        min_size = min(sizes)
        
        for fmt in formats:
            size = exported_files[fmt]['size_mb']
            compression_ratio = (1 - size/sizes[0]) * 100 if fmt != 'CSV' else 0
            efficiency_indicator = ""
            
            if size == min_size:
                efficiency_indicator = " 🏆 (En Kompakt)"
            elif size < sizes[0]:
                efficiency_indicator = f" 📉 ({compression_ratio:.1f}% küçük)"
            elif size > sizes[0]:
                efficiency_indicator = f" 📈 ({((size/sizes[0])-1)*100:.1f}% büyük)"
            
            print(f"   {fmt:8}: {size:8.2f} MB{efficiency_indicator}")
        
        print()
        print("💡 FORMAT USAGE RECOMMENDATIONS")
        print("-" * 40)
        print("📊 CSV     : Genel kullanım, data analysis")
        print("🔗 JSON    : Web API, JavaScript applications")
        print("📋 XLSX    : Business reporting, Excel users")
        print("⚡ Parquet : Big data, analytics, ML pipelines")
        
        print()
        print("✅ TÜM EXPORT İŞLEMLERİ BAŞARIYLA TAMAMLANDI!")
        print(f"📂 Toplamda 4 farklı formatta dataset oluşturuldu")
        print(f"📊 Dataset: {df.shape[0]:,} rows × {df.shape[1]} columns")
        
        # Data integrity verification
        print()
        print("🔍 DATA INTEGRITY VERIFICATION")
        print("-" * 40)
        
        # CSV verification
        df_csv = pd.read_csv(csv_file)
        csv_match = df.shape == df_csv.shape
        print(f"CSV integrity : {'✅ PASS' if csv_match else '❌ FAIL'}")
        
        # JSON verification
        df_json = pd.read_json(json_file)
        json_match = df.shape == df_json.shape
        print(f"JSON integrity: {'✅ PASS' if json_match else '❌ FAIL'}")
        
        # Excel verification
        df_xlsx = pd.read_excel(xlsx_file, sheet_name='Final_Dataset')
        xlsx_match = df.shape == df_xlsx.shape
        print(f"XLSX integrity: {'✅ PASS' if xlsx_match else '❌ FAIL'}")
        
        # Parquet verification
        df_parquet = pd.read_parquet(parquet_file)
        parquet_match = df.shape == df_parquet.shape
        print(f"Parquet integrity: {'✅ PASS' if parquet_match else '❌ FAIL'}")
        
        all_formats_valid = all([csv_match, json_match, xlsx_match, parquet_match])
        print(f"\n🎯 Overall Status: {'✅ ALL FORMATS VERIFIED' if all_formats_valid else '❌ INTEGRITY ISSUES DETECTED'}")
        
        return exported_files
        
    except FileNotFoundError:
        print(f"❌ HATA: {input_file} dosyası bulunamadı!")
        print("   Lütfen dosya adını kontrol edin.")
        return None
        
    except Exception as e:
        print(f"❌ HATA: Export işlemi sırasında hata oluştu!")
        print(f"   Hata detayı: {str(e)}")
        return None

if __name__ == "__main__":
    exported_files = export_final_dataset()
    
    if exported_files:
        print()
        print("🎉 FINAL DATASET EXPORT COMPLETED SUCCESSFULLY!")
        print("=" * 60) 