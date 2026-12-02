library(ggplot2)
genes <- read.csv("results/gc_per_gene.csv")
str(genes)
tapply(genes$gc_pct, genes$species_name, mean)

genes$species_name <- factor(genes$species_name,
                            levels = c("b_cereus", "b_subtilis", "b_licheniformis"))
levels(genes$species_name)

ggplot(genes, aes(x = species_name, y = gc_pct)) +
  geom_boxplot() +
  labs(title = "GC content of protein-coding genes in three Bacillaceae species.", x = "Species", y = "GC content (%)") + 
  scale_x_discrete(labels = c("B. cereus", "B. subtilis", "B. licheniformis")) +
  theme(axis.text.x = element_text(face = "italic"))
ggsave(
  "results/gc_boxplot.png"
)