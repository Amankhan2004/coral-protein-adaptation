"""
Coral Protein Adaptation Analysis: Amino Acid Composition Calculator

This module calculates amino acid composition from protein sequences and compares
composition between tolerant ("Stressed") and sensitive ("Stable") coral lineages.

The analysis focuses on stress-response proteins to identify sequence features
that may contribute to coral resilience under environmental stress.

Author: [Your Name]
Date: [Date]
"""

import os
import csv
from collections import Counter
from Bio import SeqIO
import pandas as pd

# Configuration constants
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
RESULTS_DIR = os.path.join(os.path.dirname(__file__), "..", "results")
FIG_DIR = os.path.join(os.path.dirname(__file__), "..", "figures")

# Standard 20 amino acids in single-letter code
STANDARD_AMINO_ACIDS = list("ACDEFGHIKLMNPQRSTVWY")

def aa_composition_from_fasta(fasta_file_path):
    """
    Calculate amino acid composition from a FASTA protein sequence file.
    
    Args:
        fasta_file_path (str): Path to the FASTA file containing protein sequence(s)
        
    Returns:
        dict: Dictionary mapping each amino acid to its percentage in the sequence.
              Keys are single-letter amino acid codes, values are percentages (0.0-1.0)
    """
    total_residues = 0
    amino_acid_counter = Counter()
    
    # Parse each sequence record in the FASTA file
    for sequence_record in SeqIO.parse(fasta_file_path, "fasta"):
        for amino_acid in str(sequence_record.seq):
            if amino_acid in STANDARD_AMINO_ACIDS:
                amino_acid_counter[amino_acid] += 1
                total_residues += 1
    
    # Handle case where no valid amino acids were found
    if total_residues == 0:
        return {aa: 0.0 for aa in STANDARD_AMINO_ACIDS}
    
    # Calculate percentage composition for each amino acid
    composition_dict = {aa: amino_acid_counter[aa] / total_residues 
                       for aa in STANDARD_AMINO_ACIDS}
    return composition_dict

def main():
    """
    Main analysis function that processes all protein sequences and generates results.
    
    This function:
    1. Loads protein metadata and environment labels
    2. Calculates amino acid composition for each protein
    3. Saves results to CSV file
    4. Prints summary of results to console
    """
    # Load protein metadata including species, protein type, and environment labels
    metadata_path = os.path.join(DATA_DIR, "metadata.csv")
    protein_metadata = pd.read_csv(metadata_path)
    
    # Store results for each protein
    analysis_results = []
    
    # Process each protein sequence
    for _, protein_row in protein_metadata.iterrows():
        # Get path to the FASTA file for this protein
        fasta_file_path = os.path.join(DATA_DIR, protein_row["file"])
        
        # Calculate amino acid composition
        amino_acid_composition = aa_composition_from_fasta(fasta_file_path)
        
        # Create result row with protein information
        result_row = {
            "file": protein_row["file"],
            "species": protein_row["species"],
            "uniprot_id": protein_row["uniprot_id"],
            "protein": protein_row["protein"],
            "environment_label": protein_row["environment_label"],
        }
        
        # Add amino acid composition as percentages (multiply by 100 for readability)
        for amino_acid in STANDARD_AMINO_ACIDS:
            result_row[f"aa_{amino_acid}"] = round(amino_acid_composition[amino_acid] * 100, 3)
        
        analysis_results.append(result_row)
    
    # Convert results to DataFrame and save
    results_dataframe = pd.DataFrame(analysis_results)
    
    # Ensure results directory exists
    os.makedirs(RESULTS_DIR, exist_ok=True)
    
    # Save results to CSV file
    output_csv_path = os.path.join(RESULTS_DIR, "aa_composition.csv")
    results_dataframe.to_csv(output_csv_path, index=False)
    print(f"Results saved to: {output_csv_path}\n")
    
    # Display summary of results (species, protein type, environment, and AA composition)
    display_columns = ["species", "protein", "environment_label"] + [f"aa_{aa}" for aa in STANDARD_AMINO_ACIDS]
    print("Summary of amino acid composition analysis:")
    print(results_dataframe[display_columns].to_string(index=False))

if __name__ == "__main__":
    main()
