import os
import pandas as pd

def final_export_summary():
    """
    Final dataset export işleminin özet raporunu oluşturur
    """
    
    print("📋 FINAL DATASET EXPORT SUMMARY REPORT")
    print("=" * 60)
    
    # Dosya listesi
    files = {
        'CSV': 'final_dataset.csv',
        'JSON': 'final_dataset.json', 
        'Excel': 'final_dataset.xlsx',
        'Parquet': 'final_dataset.parquet'
    }
    
    # Ana dataset bilgisi
    df = pd.read_csv('dataset_profile_urls_consolidated.csv')
    print(f"📊 Source Dataset: dataset_profile_urls_consolidated.csv")
    print(f"   Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
    print(f"   Memory Usage: {df.memory_usage(deep=True).sum() / 1024 / 1024:.2f} MB")
    print()
    
    print("📁 EXPORTED FILES:")
    print("-" * 40)
    
    total_size = 0
    file_info = {}
    
    for format_name, filename in files.items():
        if os.path.exists(filename):
            size_mb = os.path.getsize(filename) / (1024 * 1024)
            total_size += size_mb
            file_info[format_name] = {
                'filename': filename,
                'size_mb': size_mb,
                'status': '✅ SUCCESS'
            }
            print(f"   {format_name:8}: {filename:25} ({size_mb:6.2f} MB) ✅")
        else:
            file_info[format_name] = {
                'filename': filename,
                'size_mb': 0,
                'status': '❌ MISSING'
            }
            print(f"   {format_name:8}: {filename:25} (Missing) ❌")
    
    print()
    print("📈 SIZE COMPARISON & EFFICIENCY:")
    print("-" * 40)
    
    # En küçük dosyayı bul
    valid_sizes = [info['size_mb'] for info in file_info.values() if info['size_mb'] > 0]
    min_size = min(valid_sizes) if valid_sizes else 0
    base_size = file_info['CSV']['size_mb'] if file_info['CSV']['size_mb'] > 0 else 0
    
    for format_name, info in file_info.items():
        if info['size_mb'] > 0:
            # Karşılaştırma metrikleri
            if info['size_mb'] == min_size:
                efficiency = " 🏆 (En Kompakt)"
            elif base_size > 0:
                ratio = (info['size_mb'] / base_size - 1) * 100
                if ratio > 0:
                    efficiency = f" 📈 (+{ratio:.1f}% büyük)"
                else:
                    efficiency = f" 📉 ({abs(ratio):.1f}% küçük)"
            else:
                efficiency = ""
            
            print(f"   {format_name:8}: {info['size_mb']:6.2f} MB{efficiency}")
    
    print()
    print("💡 FORMAT USAGE RECOMMENDATIONS:")
    print("-" * 40)
    print("📊 CSV     : Genel veri analizi, Excel import/export")
    print("🌐 JSON    : Web API, JavaScript uygulamaları, NoSQL")
    print("📋 Excel   : Business raporlama, sunum, görselleştirme")
    print("⚡ Parquet : Big data, ML, analytics pipelines (en verimli)")
    
    print()
    print("📊 SUMMARY STATISTICS:")
    print("-" * 40)
    success_count = sum(1 for info in file_info.values() if info['status'] == '✅ SUCCESS')
    print(f"   Total Files Created: {success_count}/4")
    print(f"   Total Storage Used: {total_size:.2f} MB")
    print(f"   Most Efficient: Parquet ({file_info['Parquet']['size_mb']:.2f} MB)")
    print(f"   Largest File: JSON ({file_info['JSON']['size_mb']:.2f} MB)")
    
    if success_count == 4:
        print(f"\n🎉 SUCCESS: Tüm formatlar başarıyla oluşturuldu!")
        print(f"📂 Final dataset artık 4 farklı formatta kullanıma hazır!")
    else:
        print(f"\n⚠️  WARNING: {4-success_count} format eksik!")
    
    print("\n" + "=" * 60)
    return file_info

if __name__ == "__main__":
    final_export_summary() 