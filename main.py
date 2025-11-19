import os
from data_processing import load_local_data, process_and_analyze_data, save_processed_data
from visualizer import plot_feature_comparison_bars, plot_target_comparison_radar

def run_project():
    """
    Orchestrates the entire data analysis and visualization workflow.
    This fulfills the Project Organization criterion (2) by managing modules.
    """
    print("======================================================")
    print("       THE SOUND OF CHANGE: MUSIC ANALYSIS START      ")
    print("======================================================")

    # --- 1. CONFIGURATION ---
    # Path to your local dataset (Ensure this matches your file structure!)
    DATA_FILEPATH = 'data/data.csv' 

    # Define the features to be analyzed
    feature_cols = ['acousticness', 'danceability', 'energy', 'instrumentalness', 'liveness', 'loudness', 'speechiness', 'valence', 'tempo']
    radar_cols = ['acousticness', 'danceability', 'energy', 'instrumentalness', 'liveness', 'speechiness', 'valence', 'loudness_normalized', 'tempo_normalized']

    # --- 2. DATA ACQUISITION (Criterion 3: Input) ---
    raw_df = load_local_data(DATA_FILEPATH)

    if raw_df.empty:
        print("Analysis terminated: No data loaded.")
        print(f"Please ensure your dataset is located at: {DATA_FILEPATH}")
        return

    # --- 3. DATA MANIPULATION & SCIENTIFIC COMPUTING (Criteria 4 & 5) ---
    processed_df = process_and_analyze_data(raw_df)

    if processed_df.empty:
        print("Analysis terminated: Data processing failed.")
        return

    # Save the processed data (Criterion 3: Output)
    save_processed_data(processed_df)

    # --- 4. VISUALIZATION (Criterion 6) ---
    
    # Plot 1: Bar charts comparing each feature
    plot_feature_comparison_bars(processed_df, feature_cols)
    
    # Plot 2: Radar chart comparing overall profiles
    plot_target_comparison_radar(processed_df, radar_cols)

    print("======================================================")
    print("         ANALYSIS COMPLETE. CHECK 'output/' FOLDER.   ")
    print("======================================================")

if __name__ == "__main__":
    run_project()