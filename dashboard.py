import streamlit as st
import pandas as pd

# Import local modules FIRST to avoid circular import issues with plotting libraries
from data_processing import process_and_analyze_data, load_local_data

# Import plotting libraries AFTER local modules
import plotly.express as px
import plotly.graph_objects as go

# Set page configuration
st.set_page_config(layout="wide", page_title="Music Feature Analysis", page_icon="🎧")

# Configuration
DATA_FILEPATH = 'data/data.csv'

# Helper function to run the full analysis
@st.cache_data
def load_and_analyze_data():
    """Simulate loading, processing, and analyzing data."""
    raw_df = load_local_data(DATA_FILEPATH)
    if raw_df.empty:
        return None
    # Re-use the core logic from the processing module
    return process_and_analyze_data(raw_df)

def main_dashboard():
    """The main Streamlit application layout (Criterion 7)."""
    
    # --- Sidebar ---
    with st.sidebar:
        st.image("https://storage.googleapis.com/pr-newsroom-wp/1/2018/11/Spotify_Logo_RGB_White.png", width=200)
        st.header("Dashboard Controls")
        
        # Define feature columns
        feature_cols = ['acousticness', 'danceability', 'energy', 'instrumentalness', 'liveness', 'loudness', 'speechiness', 'valence', 'tempo']
        radar_cols = ['acousticness', 'danceability', 'energy', 'instrumentalness', 'liveness', 'speechiness', 'valence', 'loudness_normalized', 'tempo_normalized']
        
        # Interactive feature selection for bar chart
        st.subheader("Bar Chart Options")
        selected_feature = st.selectbox("Select a feature to compare:", [f.title() for f in feature_cols])
        
        st.markdown("---")
        
        # Interactive feature selection for radar chart
        st.subheader("Radar Chart Options")
        default_radar_features = [col for col in radar_cols if '_normalized' not in col]
        selected_radar_features = st.multiselect(
            "Select features for Radar Chart:",
            options=[col.replace('_normalized', '').title() for col in radar_cols],
            default=[f.title() for f in default_radar_features]
        )

    # --- Main Page ---
    st.title("🎧 Music Feature Analysis Dashboard")
    st.markdown(f"An interactive exploration of song attributes based on the `target` label from **`{DATA_FILEPATH}`**.")

    # Load and process data
    processed_df = load_and_analyze_data()

    if processed_df is None or processed_df.empty:
        st.error(f"Could not load data. Please ensure '{DATA_FILEPATH}' exists and contains a valid CSV file with the required columns.")
        return

    # --- Key Metrics ---
    st.markdown("### 📊 High-Level Overview")
    col1, col2, col3 = st.columns(3)
    col1.metric("Features Analyzed", len(feature_cols))
    col2.metric("Target Groups", processed_df['target'].nunique())
    col3.metric("Processed Rows", len(processed_df))
    st.markdown("---")

    # --- Section 1: Interactive Feature Comparison (Bar Chart) ---
    st.header("📈 Feature Comparison by Target")
    
    if selected_feature:
        selected_col = selected_feature.lower()
        fig_bar = px.bar(
            processed_df,
            x='target',
            y=selected_col,
            color='target', # Use target for color
            color_discrete_map={0: 'blue', 1: 'red'}, # Consistent with the radar chart
            labels={'target': 'Target Label', selected_col: f'Mean {selected_col.title()}'},
            title=f'Mean {selected_col.title()} Comparison by Target',
            template='plotly_white'
        )
        fig_bar.update_layout(showlegend=False, title_x=0.5)
        st.plotly_chart(fig_bar, use_container_width=True)

    st.markdown("---")

    # --- Section 2: Interactive Sonic Profile (Radar Chart) ---
    st.header("🕸️ Sonic Profile Comparison (Radar Chart)")
    st.markdown("This radar chart provides a holistic view of the sonic differences between the two target groups.")

    if len(processed_df) >= 2 and selected_radar_features:
        # Map selected titles back to column names (handling normalized ones)
        radar_features_to_plot = []
        for feature_title in selected_radar_features:
            feature_lower = feature_title.lower()
            if feature_lower in ['loudness', 'tempo']:
                radar_features_to_plot.append(f'{feature_lower}_normalized')
            else:
                radar_features_to_plot.append(feature_lower)

        fig_radar = go.Figure()
        # Add trace for Target 0
        fig_radar.add_trace(go.Scatterpolar(
            r=processed_df.loc[0, radar_features_to_plot].values, theta=selected_radar_features, fill='toself', name='Target = 0',
            line=dict(color='blue')
        ))
        # Add trace for Target 1
        fig_radar.add_trace(go.Scatterpolar(
            r=processed_df.loc[1, radar_features_to_plot].values, theta=selected_radar_features, fill='toself', name='Target = 1',
            line=dict(color='red')
        ))
        fig_radar.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 1], showticklabels=False)),
            showlegend=True, title_x=0.5,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig_radar, use_container_width=True)
    else:
        st.warning("Could not generate radar chart. Requires at least two target groups in the data.")

    st.markdown("---")

    # --- Section 3: Data Table ---
    with st.expander("📂 View Aggregated Data Table"):
        st.dataframe(processed_df, use_container_width=True)

if __name__ == '__main__':
    main_dashboard()