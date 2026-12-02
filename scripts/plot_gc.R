library(ggplot2)
genes <- read.csv("results/gc_per_gene.csv")
str(genes)
tapply(genes$gc_pct, genes$species_name, mean)

ggplot(genes, aes(x = species_name, y = gc_pct)) +
  geom_boxplot() +
  labs(title = "GC content of protein-coding genes in three Bacillaceae species.", x = "Species", y = "GC content (%)") + 
  scale_x_discrete(labels = c("B. cereus", "B. licheniformis", "B. subtilis")) +
  theme(axis.text.x = element_text(face = "italic"))
ggsave(
  "results/gc_boxplot.png"
)