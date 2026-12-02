"""
Project - Bacillaceae GC Content
Script - Count gc content per gene
Time  Complexity: O(n)
Space Complexity: O(n)
"""
from pathlib import Path

def parse_fasta(data: str) -> dict:
    """Returns a dict containing header -> sequence from a file"""
    sequences = {}
    for line in data.splitlines():
        if line.startswith(">"):
            header = line[1:]
            sequences[header] = ''
        else:
            sequences[header] += line
    return sequences

def gc_percent(seq: str) -> float:
    """Returns the GC content of a DNA sequence as a percentage."""
    gc_count = 0
    for char in seq:
        if char == "C" or char == 'G':
            gc_count += 1
    result = (gc_count/len(seq))*100
    return result

def get_locus_tag(header: str) -> str:
    """Returns the locus tag of a DNA sequence"""
    locus_tag = header.split("[locus_tag=")[1].split("]")[0]
    return locus_tag

def main() -> None:
    """Calculate GC % for every gene in each genome and save to a CSV."""
    root = Path(__file__).parent.parent
    results = []
    for fna_path in root.glob("data/raw/*/ncbi_dataset/data/*/cds_from_genomic.fna"):
        species_name = fna_path.parts[-5]
        sequences = parse_fasta(fna_path.read_text().strip())
        for header, seq in sequences.items():
            locus_tag = get_locus_tag(header)
            gc_pct = gc_percent(seq)
            results.append((species_name, locus_tag, gc_pct))
    lines = ["species_name,locus_tag,gc_pct"]
    for species_name, locus_tag, gc_pct in results:
        lines.append(f"{species_name},{locus_tag},{gc_pct:.2f}")
    text = "\n".join(lines)
    out_path = root /"results"/"gc_per_gene.csv"
    out_path.write_text(text)
    print(f"Wrote {len(results)} genes to {out_path}")

if __name__ == '__main__':
    main()
        
