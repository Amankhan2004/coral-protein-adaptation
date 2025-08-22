"""
Coral Protein Adaptation Analysis: Environment Comparison Plot Generator

This module generates Figure 1: a grouped bar chart comparing amino acid composition
between tolerant ("Stressed") and sensitive ("Stable") coral lineages.

The plot shows the mean percentage of each amino acid across proteins in each
environment group, allowing visual comparison of composition differences.

Author: [Your Name]
Date: [Date]
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

# Configuration constants
ROOT_DIR = os.path.dirname(__file__)
INPUT_CSV_PATH = os.path.join(ROOT_DIR, "..", "results", "aa_composition.csv")
OUTPUT_FIGURE_PATH = os.path.join(ROOT_DIR, "..", "figures", "env_grouped_bars.png")

# Plotting parameters
FIGURE_WIDTH = 12
FIGURE_HEIGHT = 5
BAR_WIDTH = 0.42
DPI = 220

def load_and_validate_data(csv_file_path):
    """
    Load amino acid composition data and validate required columns exist.
    
    Args:
        csv_file_path (str): Path to the CSV file containing amino acid composition data
        
    Returns:
        pandas.DataFrame: Loaded data with amino acid composition columns
        
    Raises:
        SystemExit: If required columns are missing from the data
    """
    data = pd.read_csv(csv_file_path)
    
    # Get all amino acid composition columns
    amino_acid_columns = [col for col in data.columns if col.startswith("aa_")]
    
    # Validate that environment label column exists
    if "environment_label" not in data.columns:
        raise SystemExit("Missing 'environment_label' column in aa_composition.csv")
    
    return data, amino_acid_columns

def validate_environment_groups(data):
    """
    Ensure both required environment groups are present in the data.
    
    Args:
        data (pandas.DataFrame): Data containing environment labels
        
    Raises:
        SystemExit: If required environment groups are missing
    """
    required_groups = {"Stressed", "Stable"}
    available_groups = set(data["environment_label"].unique())
    
    if not required_groups.issubset(available_groups):
        raise SystemExit("Need at least one row labeled 'Stressed' and one labeled 'Stable'.")

def create_grouped_bar_plot(data, amino_acid_columns):
    """
    Create a grouped bar chart comparing amino acid composition between environments.
    
    Args:
        data (pandas.DataFrame): Data containing amino acid composition
        amino_acid_columns (list): List of column names for amino acid percentages
    """
    # Calculate mean composition by environment group
    grouped_means = data.groupby("environment_label")[amino_acid_columns].mean()
    
    # Extract amino acid names (remove 'aa_' prefix)
    amino_acids = [col.replace("aa_", "") for col in amino_acid_columns]
    x_positions = range(len(amino_acids))
    
    # Create the plot
    plt.figure(figsize=(FIGURE_WIDTH, FIGURE_HEIGHT))
    
    # Plot bars for each environment group
    plt.bar([pos - BAR_WIDTH/2 for pos in x_positions], 
            grouped_means.loc["Stable"].values, 
            width=BAR_WIDTH, label="Stable")
    plt.bar([pos + BAR_WIDTH/2 for pos in x_positions], 
            grouped_means.loc["Stressed"].values, 
            width=BAR_WIDTH, label="Stressed")
    
    # Customize plot appearance
    plt.xticks(list(x_positions), amino_acids)
    plt.ylabel("Percent of residues")
    plt.title("Amino-acid composition by environment (mean across proteins)")
    plt.legend()
    plt.tight_layout()

def main():
    """
    Main function to generate the environment comparison grouped bar chart.
    
    This function:
    1. Loads and validates the amino acid composition data
    2. Creates a grouped bar chart comparing composition between environments
    3. Saves the figure as a PNG file
    """
    # Load and validate data
    data, amino_acid_columns = load_and_validate_data(INPUT_CSV_PATH)
    validate_environment_groups(data)
    
    # Create the plot
    create_grouped_bar_plot(data, amino_acid_columns)
    
    # Ensure figures directory exists and save the plot
    os.makedirs(os.path.join(ROOT_DIR, "..", "figures"), exist_ok=True)
    plt.savefig(OUTPUT_FIGURE_PATH, dpi=DPI)
    print(f"Figure saved to: {OUTPUT_FIGURE_PATH}")

if __name__ == "__main__":
    main()
