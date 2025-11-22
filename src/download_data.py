"""
Helper script to download the COMPAS dataset
Run this before executing the Jupyter notebook
"""

import pandas as pd
import os

def download_compas_data():
    """Download COMPAS dataset from ProPublica's GitHub repository"""
    
    print("Downloading COMPAS Recidivism Dataset...")
    
    url = "https://raw.githubusercontent.com/propublica/compas-analysis/master/compas-scores-two-years.csv"
    
    try:
        # Download the dataset
        df = pd.read_csv(url)
        
        # Create data directory if it doesn't exist
        os.makedirs('../data', exist_ok=True)
        
        # Save to data directory
        output_path = '../data/compas-scores-two-years.csv'
        df.to_csv(output_path, index=False)
        
        print(f"✓ Dataset downloaded successfully!")
        print(f"✓ Saved to: {output_path}")
        print(f"✓ Dataset shape: {df.shape}")
        print(f"✓ Columns: {len(df.columns)}")
        
        # Display basic info
        print("\nDataset Preview:")
        print(df.head())
        
        print("\nColumn Names:")
        print(df.columns.tolist())
        
        return True
        
    except Exception as e:
        print(f"✗ Error downloading dataset: {e}")
        print("Please check your internet connection and try again.")
        return False

if __name__ == "__main__":
    success = download_compas_data()
    
    if success:
        print("\n" + "="*60)
        print("DATASET READY FOR ANALYSIS")
        print("="*60)
        print("\nNext steps:")
        print("1. Open the Jupyter notebook: notebooks/bias_audit.ipynb")
        print("2. Run all cells to perform the bias audit")
        print("3. Review the generated visualizations in outputs/")
    else:
        print("\nPlease resolve the download issue before proceeding.")
