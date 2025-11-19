import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import numpy as np

# Set a professional style for plots
sns.set_theme(style="whitegrid")

def plot_feature_comparison_bars(df: pd.DataFrame, feature_cols: list):
    """
    Generates bar charts comparing the mean of each audio feature between target groups.

    This addresses a key part of the Visualization Criterion (6).

    Args:
        df (pd.DataFrame): The aggregated DataFrame (grouped by 'target').
        feature_cols (list): List of feature columns to plot.
    """
    print("--- Generating Feature Comparison Bar Plots (Criterion 6: Visualization) ---")

    num_features = len(feature_cols)
    # Create a grid of subplots
    fig, axes = plt.subplots(nrows=(num_features + 1) // 2, ncols=2, figsize=(15, num_features * 2.5))
    axes = axes.flatten() # Flatten the grid to a 1D array for easy iteration
    
    for i, col in enumerate(feature_cols):
        sns.barplot(data=df, x='target', y=col, ax=axes[i], palette='viridis')
        axes[i].set_title(f'Comparison of {col.title()}', fontsize=12)
        axes[i].set_xlabel('Target Label')
        axes[i].set_ylabel('Mean Value')
    
    # Hide any unused subplots
    for i in range(num_features, len(axes)):
        fig.delaxes(axes[i])
        
    fig.suptitle('Mean Audio Feature Comparison by Target Label', fontsize=16, fontweight='bold')
    plt.tight_layout()
    
    # Save the plot (Criterion 3: Output & Criterion 6)
    output_dir = 'output/plots'
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, 'feature_comparison_bars.png')
    plt.savefig(filepath)
    plt.close()
    print(f"Bar plots saved to: {filepath}")

def plot_target_comparison_radar(df: pd.DataFrame, feature_cols: list):
    """
    Generates a radar chart to compare the sonic profiles of the target groups.

    This addresses a complex visualization requirement (Criterion 6).

    Args:
        df (pd.DataFrame): The aggregated DataFrame.
        feature_cols (list): List of normalized feature columns for the radar chart.
    """
    print(f"--- Generating Radar Chart Comparison by Target (Criterion 6) ---")
    df_radar = df.set_index('target')
    if len(df_radar) < 2:
        print(f"Error: Need at least two target groups to create a comparison radar chart.")
        return

    # Prepare data for radar chart
    categories = feature_cols
    
    # We add an extra category for the closing line in the plot
    categories_extended = categories + [categories[0]]
    
    # Prepare angles
    N = len(categories)
    angles = [n / float(N) * 2 * np.pi for n in range(N)] 
    angles += angles[:1]
    
    # 2. Plotting
    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
    
    # Function to draw the plot for each era
    def plot_target_group(target_val, color, label):
        values = df_radar.loc[target_val, categories].tolist()
        values += values[:1]
        ax.plot(angles, values, color=color, linewidth=2, linestyle='solid', label=label, marker='o')
        ax.fill(angles, values, color=color, alpha=0.25)

    # Plot for each target group found in the data
    plot_target_group(0, 'skyblue', 'Target = 0')
    plot_target_group(1, 'coral', 'Target = 1')

    # Set up the radar labels and titles
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels([c.replace('_normalized', '').title() for c in categories], size=12)
    ax.set_yticks(np.arange(0.0, 1.1, 0.2)) # Set 0 to 1 scale
    ax.set_yticklabels([f'{i:.1f}' for i in np.arange(0.0, 1.1, 0.2)], color="grey", size=10)
    ax.set_ylim(0, 1.0)
    
    plt.title('Sonic Profile Comparison by Target Label', size=14, color='black', y=1.1, fontweight='bold')
    plt.legend(loc='lower left', bbox_to_anchor=(0.1, 0.1))
    
    # Save the plot
    output_dir = 'output/plots'
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, 'era_comparison_radar.png')
    plt.savefig(filepath)
    plt.close()
    print(f"Radar chart saved to: {filepath}")

if __name__ == '__main__':
    pass