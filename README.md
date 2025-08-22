# Coral Protein Adaptation Project

This repository contains the analysis code and data for investigating amino acid composition differences in stress proteins between tolerant and sensitive coral lineages.

## Project Overview

This project examines whether stress proteins from tolerant corals carry subtle sequence differences that could help explain their resilience to environmental stress. We compared amino acid composition in stress proteins from tolerant ("Stressed") and sensitive ("Stable") coral lineages, focusing on stress-response protein families including HSP70, HSP90, small HSPs, superoxide dismutase (SOD), and catalase.

## Key Findings

Our analysis revealed consistent patterns across species and protein families:
- **Tolerant lineages** show higher levels of charged amino acids (E, K) 
- **Tolerant lineages** show lower levels of disorder-prone residues (S, T)
- These differences suggest protein stability and solubility under heat stress may be tuned by small sequence changes

## Project Structure

```
coral-protein-adaptation/
├── data/                          # Input protein sequence data
│   ├── metadata.csv              # Protein metadata and environment labels
│   ├── acropora_G8HTB6.fasta    # Acropora millepora protein sequence
│   ├── orbicella_C1K2L3.fasta   # Orbicella franksi protein sequence  
│   └── pocillopora_A0A3M6TBK7.fasta  # Pocillopora damicornis protein sequence
├── src/                          # Analysis scripts
│   ├── aa_composition.py         # Main analysis: calculate amino acid composition
│   ├── plot_env_grouped_bars.py  # Generate Figure 1: AA composition by environment
│   └── plot_env_delta.py         # Generate Figure 2: Residue enrichment/depletion
├── results/                      # Output data tables
│   └── aa_composition.csv        # Main results table (Supplementary Data 1)
├── figures/                      # Generated figures
│   ├── env_grouped_bars.png              # Figure 1: AA composition by environment
│   └── env_delta_stressed_minus_stable.png # Figure 2: Residue enrichment/depletion
├── requirements.txt               # Python package dependencies
└── README.md                     # This file
```

## Data Description

### Input Data
- **Protein sequences**: FASTA files downloaded from UniProtKB and NCBI
- **Metadata**: CSV file linking proteins to species, protein families, and environment labels
- **Environment labels**: "Stressed" (tolerant) vs "Stable" (sensitive) based on published studies

### Output Data
- **Amino acid composition**: Percentage of each amino acid for each protein
- **Comparative analysis**: Enrichment/depletion patterns between tolerant and sensitive groups

## Analysis Workflow

1. **Data Processing** (`aa_composition.py`):
   - Parse FASTA protein sequences
   - Calculate amino acid composition (percentage of each residue)
   - Generate results table with all features

2. **Visualization**:
   - **Figure 1** (`plot_env_grouped_bars.py`): Compare mean AA composition between environment groups
   - **Figure 2** (`plot_env_delta.py`): Show enrichment/depletion patterns (tolerant minus sensitive)

## Dependencies and Installation

### Required Python Packages

This project requires the following Python packages beyond the standard library:

- **pandas** (≥1.3.0): Data manipulation and analysis
- **biopython** (≥1.79): Biological sequence processing
- **matplotlib** (≥3.5.0): Scientific plotting and visualization

### Installation Options

#### Option 1: Using pip (recommended)
```bash
pip install -r requirements.txt
```

#### Option 2: Using conda (if you have Anaconda/Miniconda)
```bash
conda install pandas matplotlib biopython
```

#### Option 3: Manual installation
```bash
pip install pandas>=1.3.0 matplotlib>=3.5.0 biopython>=1.79
```

**Note**: If you're using Anaconda Python distribution, you may already have pandas and matplotlib installed. You'll only need to install biopython.

## Reproducing the Analysis

### Prerequisites
Ensure you have Python 3.7+ and the required packages installed (see Dependencies section above).

### Running the Analysis
```bash
# 1. Calculate amino acid composition
cd src
python aa_composition.py

# 2. Generate Figure 1: AA composition by environment
python plot_env_grouped_bars.py

# 3. Generate Figure 2: Residue enrichment/depletion
python plot_env_delta.py
```

## Code Quality Features

This project follows best practices for scientific computing:

- **Comprehensive docstrings**: All functions include detailed documentation
- **Clear variable names**: Descriptive names that explain purpose (e.g., `amino_acid_counter`, `total_residues`)
- **No magic numbers**: All constants are defined as named variables (e.g., `FIGURE_WIDTH = 12`)
- **Modular structure**: Code is broken into logical functions with single responsibilities
- **Error handling**: Input validation and meaningful error messages
- **Comments**: Explanatory comments for complex logic and biological context

## Results Interpretation

- **Positive values** in Figure 2 indicate residues enriched in tolerant corals
- **Negative values** indicate residues depleted in tolerant corals
- **Charged residues (E, K)**: Higher in tolerant lineages, may improve protein stability
- **Disorder-prone residues (S, T)**: Lower in tolerant lineages, may reduce misfolding under stress

## Limitations and Future Work

- Current analysis focuses on overall amino acid composition
- Statistical significance testing not yet implemented
- Future work could examine specific protein domains or structural regions
- Dataset could be expanded to include more species and protein families

## References

This work builds on coral stress biology literature including studies by Barshis et al. (2013), Dixon et al. (2020), and others examining coral resilience mechanisms.

## Data Availability

All protein sequences were downloaded from public databases (UniProtKB, NCBI) in August 2025. Processed datasets and analysis code are provided in this repository for reproducibility.

## Troubleshooting

If you encounter issues:

1. **Import errors**: Ensure all required packages are installed (see Dependencies section)
2. **File not found errors**: Make sure you're running scripts from the `src/` directory
3. **Permission errors**: Ensure you have write access to create the `results/` and `figures/` directories

For additional help, check that your Python environment has the required packages:
```bash
python -c "import pandas, matplotlib, Bio; print('All packages available')"
```
