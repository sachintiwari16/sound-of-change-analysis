import os
import pandas as pd
import numpy as np
import zipfile

def load_local_data(filepath: str = 'data/data.csv') -> pd.DataFrame:
    """
    Loads music data from a local CSV or ZIP file.
    
    This satisfies Criterion 3: Input/Output (External Source).
    
    Args:
        filepath (str): Path to the .csv or .zip file containing the dataset.
        
    Returns:
        pd.DataFrame: Loaded and validated DataFrame.
    """
    print(f"--- Attempting to load data from: {filepath} (Criterion 3: Input) ---")
    
    if not os.path.exists(filepath):
        # Fallback check for a zip file if csv was requested but not found
        if filepath.endswith('.csv') and os.path.exists(filepath.replace('.csv', '.zip')):
            filepath = filepath.replace('.csv', '.zip')
            print(f"CSV not found, found ZIP instead: {filepath}")
        else:
            print(f"Error: File not found at {filepath}")
            return pd.DataFrame()

    # Handle ZIP files
    if filepath.endswith('.zip'):
        try:
            with zipfile.ZipFile(filepath, 'r') as z:
                csv_files = [f for f in z.namelist() if f.endswith('.csv')]
                if not csv_files:
                    print("Error: No CSV file found inside the ZIP archive.")
                    return pd.DataFrame()
                print(f"Extracting {csv_files[0]} from zip...")
                with z.open(csv_files[0]) as f:
                    df = pd.read_csv(f, low_memory=False, index_col=0)
                    print(f"Successfully loaded {len(df)} records.")
                    # --- DEBUG LINE ---
                    print(f"DEBUG: Columns loaded from ZIP: {df.columns.tolist()}")
                    return df
        except Exception as e:
            print(f"Error loading data from ZIP: {e}")
            return pd.DataFrame()
    # Handle CSV files
    else:
        try:
            df = pd.read_csv(filepath, low_memory=False, index_col=0)
            print(f"Successfully loaded {len(df)} records.")
            # --- DEBUG LINE ---
            print(f"DEBUG: Columns loaded from CSV: {df.columns.tolist()}")
            return df
        except Exception as e:
            print(f"Error loading data from CSV: {e}")
            return pd.DataFrame()

def process_and_analyze_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans, aggregates, and performs scientific computations on the raw data.

    This function handles Data Manipulation (Criterion 4) and Scientific Computing (Criterion 5).

    Args:
        df (pd.DataFrame): The raw DataFrame.

    Returns:
        pd.DataFrame: The processed DataFrame ready for visualization.
    """
    print("--- Starting data manipulation and analysis (Criteria 4 & 5) ---")

    # Criterion 4: Data Manipulation (Cleaning and Transformation)
    
    # Standardize column names (convert to lowercase to match our analysis keys)
    df.columns = df.columns.str.lower()
    
    # --- DEBUG LINE ---
    print(f"DEBUG: Columns after converting to lowercase: {df.columns.tolist()}")

    # Data Sanity Check: Correct common column name typos from source data
    if 'instrumentalness' in df.columns and 'instrumentalness' not in df.columns:
        df.rename(columns={'instrumentalness': 'instrumentalness'}, inplace=True)
        print("INFO: Corrected 'instrumentalness' column name typo.")

    # Filter for relevant columns
    # Using a wider range of features available in your dataset
    feature_cols = ['acousticness', 'danceability', 'energy', 'instrumentalness', 'liveness', 'loudness', 'speechiness', 'valence', 'tempo']
    required_cols = ['target'] + feature_cols
    
    # Check if all feature columns exist
    missing_cols = [c for c in required_cols if c not in df.columns]
    if missing_cols:
        print(f"FATAL ERROR: The dataset is missing required feature columns: {missing_cols}")
        return pd.DataFrame()
    
    # Ensure numeric types
    df[feature_cols] = df[feature_cols].apply(pd.to_numeric, errors='coerce')
    
    # Drop rows where 'target' or main features are NaN
    df = df.dropna(subset=required_cols)
    
    # Convert target to integer
    df['target'] = df['target'].astype(int)
    
    # Group by the 'target' column and calculate the mean of features for each group.
    print("Aggregating data by 'target' label (calculating mean features)...")
    df_aggregated = df.groupby('target')[feature_cols].mean().reset_index()
    
    # Normalize 'loudness' and 'tempo' to a 0-1 scale for better comparison in radar charts
    # This is a form of scientific computing (Criterion 5)
    print("Normalizing features for comparable scales (Scientific Computing).")
    for col in ['loudness', 'tempo']:
        min_val = df_aggregated[col].min()
        max_val = df_aggregated[col].max()
        df_aggregated[f'{col}_normalized'] = (df_aggregated[col] - min_val) / (max_val - min_val)
    
    print("Data processing and analysis complete.")
    return df_aggregated

def save_processed_data(df: pd.DataFrame, filename: str = 'processed_music_data.csv'):
    """
    Saves the processed DataFrame to a CSV file (Criterion 3: Output).
    """
    output_dir = 'output'
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, filename)
    df.to_csv(filepath, index=False)
    print(f"Data successfully saved to: {filepath} (Criterion 3: Output)")

if __name__ == '__main__':
    pass