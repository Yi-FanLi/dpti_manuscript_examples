# dpti_manuscript_examples

This repository contains the examples and supporting data presented in the dpti
manuscript.

- `silica/`: input files (`input/`), models (`models/`), and post-processed dpti
  outputs (`output/`) for the silica example.
- `water/`: input files (`input/`), model (`models/`), and post-processed dpti
  outputs (`output/`) for the ice Ih--liquid water example.
- `paper_data/`: rendered figures, plotting notebooks, and machine-readable
  table values keyed to the figure and table numbers in the paper.

Post-processed outputs are compact files written by the dpti compute steps, such
as `result.json`, `hti.out`, `pb.out`, and `dpdt.out`. Where a matching input case
exists, `output/<case>/` uses the same name as `input/<case>/`. Large MD
trajectories and task logs are not included.
