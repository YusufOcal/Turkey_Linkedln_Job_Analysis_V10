import pandas as pd
import os

def export_final_dataset():
    """
    Final dataset'i farklı formatlarda export eden basit fonksiyon
    """
    
    print("🚀 FINAL DATASET EXPORT - Basit Versiyon")
    print("=" * 50)
    
    # Son dataset dosyasını yükle
    input_file = 'dataset_profile_urls_consolidated.csv'
    
    try:
        print(f"📂 Dataset yükleniyor: {input_file}")
        df = pd.read_csv(input_file)
        print(f"✅ Dataset yüklendi: {df.shape[0]:,} rows × {df.shape[1]} columns")
        
        # 1. CSV Export
        print("\n1️⃣ CSV Export...")
        df.to_csv('final_dataset.csv', index=False)
        csv_size = os.path.getsize('final_dataset.csv') / (1024 * 1024)
        print(f"   ✅ final_dataset.csv ({csv_size:.2f} MB)")
        
        # 2. JSON Export
        print("2️⃣ JSON Export...")
        try:
            df.to_json('final_dataset.json', orient='records', indent=2)
            json_size = os.path.getsize('final_dataset.json') / (1024 * 1024)
            print(f"   ✅ final_dataset.json ({json_size:.2f} MB)")
        except Exception as e:
            print(f"   ❌ JSON export hatası: {e}")
        
        # 3. Excel Export
        print("3️⃣ Excel Export...")
        try:
            df.to_excel('final_dataset.xlsx', sheet_name='Final_Dataset', index=False)
            xlsx_size = os.path.getsize('final_dataset.xlsx') / (1024 * 1024)
            print(f"   ✅ final_dataset.xlsx ({xlsx_size:.2f} MB)")
        except Exception as e:
            print(f"   ❌ Excel export hatası: {e}")
        
        # 4. Parquet Export
        print("4️⃣ Parquet Export...")
        try:
            df.to_parquet('final_dataset.parquet', index=False)
            parquet_size = os.path.getsize('final_dataset.parquet') / (1024 * 1024)
            print(f"   ✅ final_dataset.parquet ({parquet_size:.2f} MB)")
        except Exception as e:
            print(f"   ❌ Parquet export hatası: {e}")
        
        print(f"\n🎉 Export işlemi tamamlandı!")
        
    except Exception as e:
        print(f"❌ Genel hata: {e}")

if __name__ == "__main__":
    export_final_dataset() 