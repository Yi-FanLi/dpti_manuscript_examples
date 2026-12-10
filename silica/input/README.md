# Silica Input Files

These JSON files are the dpti inputs used for the silica example in the
manuscript.

- `coesite_1600K_5GPa/`, `coesite_2000K_5GPa/`,
  `beta_quartz_1600K_5GPa/`, and `beta_quartz_2000K_5GPa/` contain the
  equilibrium, HTI, TTI, and pTI inputs for the crystalline anchor states.
- `melt_3200K_5GPa/` and `melt_3300K_5GPa/` contain the corresponding inputs
  for the silica melt anchor states.
- `melt_3300K_5GPa_noneq/` contains the nonequilibrium switching inputs for the
  comparison with equilibrium HTI in Section V of the Supporting Information.
- `gdi_coesite_beta_quartz/`, `gdi_coesite_melt/`, and
  `gdi_beta_quartz_melt/` contain the GDI inputs for the propagated phase
  boundaries.

Model paths have been adjusted to point to the committed files in
`../models/`.
