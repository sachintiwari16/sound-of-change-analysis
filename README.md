# 🎵 The Sound of Change: Music Feature Analysis

This data analysis project explores the sonic differences in music based on a binary classification label. The application processes a dataset of songs, aggregates their audio features (like danceability, energy, and acousticness), and provides both static and interactive visualizations to compare the sonic profiles of two distinct groups of songs.

The project includes a main script for batch processing and an interactive web dashboard built with Streamlit for a more user-friendly analysis.

<!-- It's recommended to replace this with a real screenshot of your dashboard -->

## Key Features

-   **Data Processing**: Cleans and aggregates song data from a CSV file using `pandas`.
-   **Feature Normalization**: Uses `numpy` to normalize features like `loudness` and `tempo` for accurate comparison on a 0-1 scale.
-   **Static Visualizations**: Generates and saves bar and radar charts to the `output/` directory using `matplotlib` and `seaborn`.
-   **Interactive Dashboard**: A user-friendly web application built with `Streamlit` and `Plotly` for dynamic data exploration.

## Data Source

This project is designed to work with a CSV file containing song data. The expected dataset should have various audio feature columns and a `target` column (containing values 0 or 1) for classification.

The required columns are:
-   `acousticness`
-   `danceability`
-   `energy`
-   `instrumentalness`
-   `liveness`
-   `loudness`
-   `speechiness`
-   `valence`
-   `tempo`
-   `target`

A sample `data.csv` is expected to be in the `/data` directory.

## Libraries & Dependencies

The project relies on the following major Python libraries:

-   `pandas` & `numpy` for data manipulation and numerical analysis.
-   `matplotlib` & `seaborn` for generating static plots.
-   `streamlit` for the interactive web dashboard.
-   `plotly` for creating interactive charts in the dashboard.

All dependencies are listed in the `requirements.txt` file.

## Project Structure

```
SOUND_OF_CHANGE_PROJECT/
├── data/
│   └── data.csv            # Input dataset
├── output/                 # Stores generated plots and processed data
├── .gitignore              # Specifies files for Git to ignore
├── dashboard.py            # The Streamlit interactive web application
├── data_processing.py      # All data loading and cleaning logic
├── main.py                 # Main script to run the batch analysis
├── README.md               # Project documentation (this file)
├── requirements.txt        # Project dependencies
└── visualizer.py           # Logic for creating static plots
```

# Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

# Prerequisites

- Python 3.8 or higher
-   `pip` (Python package installer)

# Installation

1.  *Clone the repository:**
 ```sh
    git clone <your-repository-url>
    git clone https://github.com/sachintiwari16/sound-of-change-analysis.git
    cd sound_of_change_project
 ```

2.  *Create and activate a virtual environment (recommended):**
 ```sh
    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate

    # For Windows
    python -m venv venv
    .\venv\Scripts\activate
 ```

3.  *Install the required packages:**
 ```sh
    pip install -r requirements.txt
 ```

# Usage

There are two ways to run this project:

# 1. Run the Main Analysis Script
This will process the data from `data/data.csv` and save the resulting plots and processed data file into the `output/` directory.
```sh
python main.py
```

# 2. Launch the Interactive Dashboard
To explore the data interactively, run the Streamlit app.
```sh
streamlit run dashboard.py
```
Then, open your web browser to the local URL provided by Streamlit (usually `http://localhost:8501`).
