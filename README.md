# tp53-sequence-analysis
Python analysis of human tp53 mRNA : GC content, coding sequence and protein analysis 
# TP53 sequence analysis

Data: Human TP53 mRNA, transcript variant 1, from NCBI (accession NM_000546.6)

What the script does:
- Calculates GC content
- Extracts the coding sequence (CDS, positions 143 to 1324)
- Translates the CDS into protein using Biopython

Results:
- mRNA length: 2512 bases
- GC content: 53.38%
- CDS length: 1182 bases
- Protein length: 393 amino acids

How to run:
1. Install Biopython: `python -m pip install biopython`
2. Keep `tp53.py` and `sequence.fasta` in the same folder
3. From that folder, run: `python tp53.py`
