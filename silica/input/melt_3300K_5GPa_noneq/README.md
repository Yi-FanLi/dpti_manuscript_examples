# Nonequilibrium Switching for the Silica Melt (SI Section V)

Inputs for the nonequilibrium (forward and backward switching) calculation of the
Gibbs free energy of the silica melt at 3300 K and 5 GPa, which is compared with
equilibrium HTI in Section V of the Supporting Information (Figs. S5 and S6,
Table S2).

- `hti_liq_noneq.json`: switching protocol. The reference system, the three-step
  path (soft-core LJ on, DP on, soft-core LJ off), and the soft-core LJ parameters
  are those of the equilibrium HTI input in `../melt_3300K_5GPa/hti.json`.
- `conf.lmp`: starting configuration of every cycle, the NVT-equilibrated
  648-atom configuration used for the equilibrium HTI calculations.
- `lammps_examples/`: one generated LAMMPS input per step (first cycle, at the
  switching times used in the paper: 1 ns for step 1 and 2 ns for steps 2 and 3).
  The inputs of the other cycles differ only in the random seeds, and those of the
  other switching times only in `NSTEPS_SWITCH`. They expect `conf.lmp` and the DP
  model as `graph.pb` in the working directory, and require LAMMPS with the FEP
  package and the DeePMD-kit plugin.

Protocol (`noneq` section of the JSON):

- Each cycle equilibrates at the starting state of a step, switches lambda
  linearly in time over `switch_steps` MD steps (forward), equilibrates at the other
  end state, and switches back (backward). Timestep 2 fs, Langevin thermostat with a
  damping time of 0.1 ps; lambda is updated every MD step and dU/dlambda is written
  every 10 steps.
- Switching times: 100, 250, and 1000 ps for step 1; 250, 500, 1000, and 2000 ps
  for steps 2 and 3; four cycles each, with independent velocities and thermostat
  seeds.
- Equilibration before each switch: 50 ps in step 1; in steps 2 and 3, 0.1 and
  0.2 ns at the end states without DP and without LJ, respectively, and 0.5 ns at
  the intermediate state of LJ added to DP.
- Each step's free-energy change is the linear-response estimate
  dA = (W_f - W_b)/2 and the dissipated energy is Q = (W_f + W_b)/2, averaged over
  the cycles; the uncertainties are standard errors over the cycles.

The task directories were generated and analyzed with the `hti_liq_noneq` command
of dpti (`dpti hti_liq_noneq gen hti_liq_noneq.json` and
`dpti hti_liq_noneq compute <job> -t gibbs --pv 0.3952487 --pv-err 0.0001294`),
developed for this comparison in the `noneq-hti-liq` branch
(https://github.com/deepmodeling/dpti/pull/172). The processed outputs are in
`../../output/melt_3300K_5GPa_noneq/`.
