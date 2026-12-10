# Paper Figure and Table Data

This directory collects the figure files, plotting notebooks, and table values
used in the dpti manuscript. File names are keyed to the figure and table
numbers in the paper.

## Figures

Rendered figures are in `figures/main/` and `figures/si/`.

| Paper item | File |
| --- | --- |
| Figure 1 | `figures/main/figure_01_workflow.pdf` |
| Figure 2 | `figures/main/figure_02_silica_solid_hti_integrands.pdf` |
| Figure 3 | `figures/main/figure_03_silica_melt_soft_lj_training.pdf` |
| Figure 4 | `figures/main/figure_04_silica_melt_hti_integrands.pdf` |
| Figure 5 | `figures/main/figure_05_silica_hti_refinement.pdf` |
| Figure 6 | `figures/main/figure_06_silica_solid_pti.pdf` |
| Figure 7 | `figures/main/figure_07_silica_tti_solid_melt.pdf` |
| Figure 8 | `figures/main/figure_08_silica_solid_solid_gdi.pdf` |
| Figure 9 | `figures/main/figure_09_silica_solid_melt_gdi.pdf` |
| Figure 10a | `figures/main/figure_10a_silica_triple_point_zoom.pdf` |
| Figure 10b | `figures/main/figure_10b_silica_phase_diagram.pdf` |
| Figure 11 | `figures/main/figure_11_ice_hti_integrands.pdf` |
| Figure 12 | `figures/main/figure_12_water_hti_integrands.pdf` |
| Figure 13 | `figures/main/figure_13_water_tti_melting.pdf` |
| Figure 14 | `figures/main/figure_14_water_gdi_phase_boundary.pdf` |
| Figure S1 | `figures/si/figure_s01_silica_spring_k_check.pdf` |
| Figure S2 | `figures/si/figure_s02_silica_pti_anchor_consistency.pdf` |
| Figure S3 | `figures/si/figure_s03_silica_solid_tti_anchor_consistency.pdf` |
| Figure S4 | `figures/si/figure_s04_silica_melt_tti_anchor_consistency.pdf` |
| Figure S5 | `figures/si/figure_s05_silica_melt_noneq_switching_time.pdf` |
| Figure S6 | `figures/si/figure_s06_silica_melt_noneq_integrands.pdf` |

The plotting notebooks are in `figures/source_notebooks/`. The notebook file
names follow the same figure-number convention as the rendered figure files.
Figure 1 is a workflow schematic and has no numerical plotting notebook.
Figures S5 and S6 are plotted by Python scripts with the same names, which read
the processed outputs in `../silica/output/melt_3300K_5GPa_noneq/`.

## Tables

Machine-readable table values are in `tables/`.

| Paper item | File |
| --- | --- |
| Table 1 | `tables/table_01_silica_npt_results.csv` |
| Table 2 | `tables/table_02_silica_solid_hti_contributions.csv` |
| Table 3 | `tables/table_03_silica_melt_lj_parameters.csv` |
| Table 4 | `tables/table_04_silica_melt_hti_contributions.csv` |
| Table 5 | `tables/table_05_silica_hti_refinement_comparison.csv` |
| Table 6 | `tables/table_06_water_npt_results.csv` |
| Table 7 | `tables/table_07_ice_hti_contributions.csv` |
| Table 8 | `tables/table_08_water_hti_contributions.csv` |
| Table S2 | `tables/table_s02_silica_melt_noneq_comparison.csv` |

Values containing parenthetical uncertainties are preserved as strings exactly
as reported in the manuscript tables.

## Processed Outputs

Post-processed dpti output files are stored with each example, in
`../silica/output/` and `../water/output/`, next to the corresponding input files.
