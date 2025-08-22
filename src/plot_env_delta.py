"""
Coral Protein Adaptation Analysis: Residue Enrichment/Depletion Plot Generator

This module generates Figure 2: a bar chart showing the difference in amino acid
composition between tolerant ("Stressed") and sensitive ("Stable") coral lineages.

The plot displays enrichment (positive values) and depletion (negative values)
of each amino acid in tolerant proteins relative to sensitive ones, highlighting
key sequence differences that may contribute to resilience.

Author: [Your Name]
Date: [Date]
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

# Configuration constants
ROOT_DIR = os.path.dirname(__file__)
INPUT_CSV_PATH = os.path.join(ROOT_DIR, "..", "results", "aa_composition.csv")
OUTPUT_FIGURE_PATH = os.path.join(ROOT_DIR, "..", "figures", "env_delta_stressed_minus_stable.png")

# Plotting parameters
FIGURE_WIDTH = 12
FIGURE_HEIGHT = 5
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
        raise SystemExit("Need both 'Stressed' and 'Stable' rows to compute a delta.")

def calculate_composition_differences(data, amino_acid_columns):
    """
    Calculate the difference in amino acid composition between environment groups.
    
    Args:
        data (pandas.DataFrame): Data containing amino acid composition
        amino_acid_columns (list): List of column names for amino acid percentages
        
    Returns:
        pandas.Series: Difference in composition (Stressed minus Stable) for each amino acid
    """
    # Calculate mean composition by environment group
    grouped_means = data.groupby("environment_label")[amino_acid_columns].mean()
    
    # Calculate difference: Stressed (tolerant) minus Stable (sensitive)
    # Positive values indicate enrichment in tolerant corals
    # Negative values indicate depletion in tolerant corals
    composition_delta = grouped_means.loc["Stressed"] - grouped_means.loc["Stable"]
    
    # Sort by magnitude (absolute value) in descending order
    # This makes the biggest differences most prominent
    sorted_delta = composition_delta.reindex(composition_delta.abs().sort_values(ascending=False).index)
    
    return sorted_delta

def create_delta_bar_plot(composition_delta):
    """
    Create a bar chart showing amino acid enrichment/depletion patterns.
    
    Args:
        composition_delta (pandas.Series): Difference in composition between groups
    """
    # Extract amino acid names (remove 'aa_' prefix)
    amino_acids = [col.replace("aa_", "") for col in composition_delta.index]
    
    # Create the plot
    plt.figure(figsize=(FIGURE_WIDTH, FIGURE_HEIGHT))
    
    # Create bars showing enrichment (positive) and depletion (negative)
    plt.bar(amino_acids, composition_delta.values)
    
    # Add horizontal line at zero for reference
    plt.axhline(0, linewidth=1, color='black')
    
    # Customize plot appearance
    plt.ylabel("Percent difference (Stressed − Stable)")
    plt.title("Residues enriched (↑) or depleted (↓) in stressed proteins")
    plt.tight_layout()

def main():
    """
    Main function to generate the residue enrichment/depletion bar chart.
    
    This function:
    1. Loads and validates the amino acid composition data
    2. Calculates differences in composition between environment groups
    3. Creates a bar chart showing enrichment and depletion patterns
    4. Saves the figure as a PNG file
    """
    # Load and validate data
    data, amino_acid_columns = load_and_validate_data(INPUT_CSV_PATH)
    validate_environment_groups(data)
    
    # Calculate composition differences between groups
    composition_delta = calculate_composition_differences(data, amino_acid_columns)
    
    # Create the plot
    create_delta_bar_plot(composition_delta)
    
    # Ensure figures directory exists and save the plot
    os.makedirs(os.path.join(ROOT_DIR, "..", "figures"), exist_ok=True)
    plt.savefig(OUTPUT_FIGURE_PATH, dpi=DPI)
    print(f"Figure saved to: {OUTPUT_FIGURE_PATH}")

if __name__ == "__main__":
    main()
