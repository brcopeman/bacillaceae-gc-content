# Bacillaceae GC Content

Compares the GC content of protein-coding genes across three *Bacillus* genomes, using a shell → Python → R workflow.

## Question

Do closely related *Bacillus* species differ in the GC content of their genes, and how much does GC vary between genes within a single genome?

## Data

Coding sequences (CDS) for the NCBI reference genome of each species were downloaded with the NCBI [`datasets`](https://www.ncbi.nlm.nih.gov/datasets/docs/v2/command-line-tools/download-and-install/) command-line tool.

| Species | Accession | Genes (CDS) |
|---|---|---|
| *Bacillus cereus* | GCF_006094295.1 | 5,451 |
| *Bacillus subtilis* 168 | GCF_000009045.1 | 4,237 |
| *Bacillus licheniformis* | GCF_034478925.1 | 4,275 |

Raw data is not included in this repo. See **How to run** to download it.

## Methods

1. **Shell:** download each genome's CDS file with `datasets`, unzip it into `data/raw/<species>/`, and count genes with `grep -c "^>"`.
2. **Python** (`scripts/gc_per_gene.py`): parse each FASTA file, extract each gene's `locus_tag` from its header, calculate GC % per gene, and write all genes to `results/gc_per_gene.csv`.
3. **R** (`scripts/plot_gc.R`): summarize GC % by species and plot the distributions with ggplot2.

## Results

![GC content of protein-coding genes in three Bacillaceae species](results/gc_boxplot.png)

| Species | Mean GC per gene |
|---|---|
| *B. cereus* | 35.4% |
| *B. subtilis* | 43.1% |
| *B. licheniformis* | 46.2% |

*B. cereus* genes are clearly lower in GC than those of the other two species: its interquartile range does not overlap theirs. *B. subtilis* and *B. licheniformis* are similar, with *B. licheniformis* slightly higher. The per-gene means are close to the published whole-genome GC content of each species.

## Possible next steps

All three genomes have a long tail of genes with unusually low GC compared to the rest of the genome. Genes with atypical composition are sometimes acquired by horizontal gene transfer (for example from phages or plasmids). A next step would be to look at what these outlier genes encode and whether they cluster together in the genome.

## How to run

Requirements: Linux or WSL, Python 3, R with ggplot2, and the NCBI `datasets` tool.

```bash
# 1. Get the NCBI datasets tool
curl https://ftp.ncbi.nlm.nih.gov/pub/datasets/command-line/v2/linux-amd64/datasets --output datasets
chmod +x datasets

# 2. Download and unzip each genome's coding sequences
for species in "Bacillus subtilis" "Bacillus cereus" "Bacillus licheniformis"; do
    name=$(echo "$species" | awk '{print "b_" $2}')
    ./datasets download genome taxon "$species" --reference --include cds --filename "data/raw/$name.zip"
    unzip "data/raw/$name.zip" -d "data/raw/$name"
done

# 3. Calculate GC % per gene
python3 scripts/gc_per_gene.py

# 4. Make the summary and plot: open scripts/plot_gc.R in RStudio
#    with the working directory set to the project root, and run it
```

Note: `datasets --reference` returns NCBI's current reference genome, which may change over time. The accessions above are the ones used for these results.

## Acknowledgements

I used an AI assistant (Claude) as a tutor while building this project, for guidance and code review. The shell commands, Python and R code are my own; the README was drafted with AI help and edited by me.