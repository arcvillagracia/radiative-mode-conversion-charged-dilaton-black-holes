# Reproducibility

This repository provides the reference calculations associated with **Radiative mode conversion and asymptotic scattering structure of charged dilaton black holes**.

## Figure-to-equation map

| Paper output | Public calculation | Paper equations / values |
|---|---|---|
| Fig. 5 | scalar angular density | normalized \(|Y_{30}|^2\) pattern and reported scalar fraction |
| Fig. 6 | \(m=1\) electromagnetic angular power | Eq. (251), \(C_+=0.0829344498\), \(C_-=0.0530979553\) |
| Fig. 7 | \(m=3\) electromagnetic angular power | Eqs. (255)-(257) |
| Fig. 8 | prepared helicity angular power | Eqs. (259)-(263) |
| Fig. 23 | background geometric and thermodynamic ratios | Eqs. (E8)-(E12) |

## Commands

Generate all supported figures:

\`\`\`bash
python reproduce_figures.py --figure all
\`\`\`

Generate one figure:

\`\`\`bash
python reproduce_figures.py --figure 23
\`\`\`

Run the numerical checks:

\`\`\`bash
python -m unittest discover -s tests -v
\`\`\`

## Numerical checks

The reference tests verify:

- \(\int |Y_{30}|^2\,d\Omega=1\);
- phase independence of the integrated power for the \(m=1\) and \(m=3\) angular distributions;
- the Fig. 5 polar-axis density \(0.29205\ {\rm sr}^{-1}\);
- at \(M=1\), \(Q/M=0.8\), \(a=2\): \(b_c/M=4.671481\), \(M T_H=0.041428\), and \(S_{BH}/M^2=9.217545\).

The scripts use deterministic grids. No network access or runtime downloads are required.

## Output

By default, each figure is written in PNG, PDF, and SVG format under \`output/\`. The numerical reference values are stored in \`reference/reference_values.json\`.
