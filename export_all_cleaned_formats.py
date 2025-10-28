#!/usr/bin/env python3
"""
Export final_dataset_categorized.csv to multiple formats with new naming
Creates: final_dataset_all_cleaned.{csv,json,xlsx,parquet}
"""

import pandas as pd
import numpy as np
import os
from datetime import datetime

def main():
    print("=" * 60)
    print("FINAL DATASET ALL CLEANED - MULTI-FORMAT EXPORT")
    print("=" * 60)
    
    # Load the final categorized dataset
    input_file = 'final_dataset_categorized.csv'
    
    if not os.path.exists(input_file):
        print(f"❌ Error: {input_file} not found!")
        return
    
    print(f"📂 Loading {input_file}...")
    df = pd.read_csv(input_file)
    
    print(f"✅ Dataset loaded successfully!")
    print(f"   📊 Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
    print(f"   💾 Memory usage: {df.memory_usage(deep=True).sum() / 1024 / 1024:.2f} MB")
    
    # Define export operations
    export_operations = [
        {
            'format': 'CSV',
            'filename': 'final_dataset_all_cleaned.csv',
            'function': lambda: df.to_csv('final_dataset_all_cleaned.csv', index=False),
            'description': 'Universal compatibility format'
        },
        {
            'format': 'JSON',
            'filename': 'final_dataset_all_cleaned.json',
            'function': lambda: df.to_json('final_dataset_all_cleaned.json', orient='records', indent=2),
            'description': 'Web/API integration format'
        },
        {
            'format': 'Excel',
            'filename': 'final_dataset_all_cleaned.xlsx',
            'function': lambda: df.to_excel('final_dataset_all_cleaned.xlsx', sheet_name='All_Cleaned_Dataset', index=False),
            'description': 'Business reporting format'
        },
        {
            'format': 'Parquet',
            'filename': 'final_dataset_all_cleaned.parquet',
            'function': lambda: df.to_parquet('final_dataset_all_cleaned.parquet', index=False, compression='snappy'),
            'description': 'Big data analytics format'
        }
    ]
    
    print("\n🚀 Starting multi-format export operations...")
    print("-" * 60)
    
    export_results = []
    
    for i, operation in enumerate(export_operations, 1):
        try:
            print(f"{i}. Exporting {operation['format']} format...")
            
            # Execute export
            operation['function']()
            
            # Verify file creation and get size
            if os.path.exists(operation['filename']):
                file_size = os.path.getsize(operation['filename']) / (1024 * 1024)  # MB
                print(f"   ✅ {operation['filename']} created successfully!")
                print(f"   📁 File size: {file_size:.2f} MB")
                print(f"   📝 Purpose: {operation['description']}")
                
                export_results.append({
                    'format': operation['format'],
                    'filename': operation['filename'],
                    'size_mb': file_size,
                    'status': 'Success'
                })
            else:
                print(f"   ❌ Failed to create {operation['filename']}")
                export_results.append({
                    'format': operation['format'],
                    'filename': operation['filename'],
                    'size_mb': 0,
                    'status': 'Failed'
                })
                
        except Exception as e:
            print(f"   ❌ Error exporting {operation['format']}: {str(e)}")
            export_results.append({
                'format': operation['format'],
                'filename': operation['filename'],
                'size_mb': 0,
                'status': f'Error: {str(e)}'
            })
        
        print()
    
    # Summary report
    print("=" * 60)
    print("EXPORT SUMMARY REPORT")
    print("=" * 60)
    
    successful_exports = sum(1 for result in export_results if result['status'] == 'Success')
    total_exports = len(export_results)
    
    print(f"📊 Export Success Rate: {successful_exports}/{total_exports} ({successful_exports/total_exports*100:.1f}%)")
    print(f"📂 Source Dataset: {input_file}")
    print(f"📅 Export Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    print("\n📋 Detailed Export Results:")
    print("-" * 60)
    
    for result in export_results:
        status_emoji = "✅" if result['status'] == 'Success' else "❌"
        print(f"{status_emoji} {result['format']:8} | {result['filename']:35} | {result['size_mb']:8.2f} MB | {result['status']}")
    
    if successful_exports == total_exports:
        print(f"\n🎉 All {total_exports} export operations completed successfully!")
        print("📦 Files ready for distribution and analysis!")
        
        # Calculate total storage
        total_storage = sum(result['size_mb'] for result in export_results if result['status'] == 'Success')
        print(f"💾 Total storage used: {total_storage:.2f} MB")
        
        # Find most efficient format
        successful_results = [r for r in export_results if r['status'] == 'Success']
        if successful_results:
            most_efficient = min(successful_results, key=lambda x: x['size_mb'])
            print(f"🏆 Most efficient format: {most_efficient['format']} ({most_efficient['size_mb']:.2f} MB)")
    else:
        print(f"\n⚠️  {total_exports - successful_exports} export operations failed.")
        print("Please check the error messages above.")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    main() 