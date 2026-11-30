# Radiative mode conversion and asymptotic scattering structure of charged dilaton black holes

Reference code accompanying the paper **Radiative mode conversion and asymptotic scattering structure of charged dilaton black holes**.

**Author:** Al Rey Villagracia  
**Affiliation:** Department of Physics, De La Salle University, Manila, Philippines 0922  
**Email:** al.villagracia@dlsu.edu.ph

## Overview

The software evaluates the equations reported in the paper using the stated parameter choices and reproduces the corresponding angular-conversion and stationary-background figures.

The current reference calculations reproduce:

- Fig. 5, scalar angular emission from the normalized \(Y_{30}\) pattern;
- Fig. 6, \(m=1\) polar-axial interference from Eq. (251);
- Fig. 7, \(m=3\) polar-axial interference from Eq. (255);
- Fig. 8, the prepared single-mode helicity combinations from Eqs. (259)-(263);
- Fig. 23, exact Gibbons-Maeda background ratios from Eqs. (E8)-(E12).

## Requirements

Python 3.12 with NumPy and Matplotlib.

Using conda:

\`\`\`bash
conda env create -f environment.yml
conda activate p3a-reference
\`\`\`

or:

\`\`\`bash
python -m pip install -r requirements.txt
\`\`\`

## Reproduce the figures

\`\`\`bash
python reproduce_figures.py --figure all
\`\`\`

Individual figures can be generated with \`--figure 5\`, \`6\`, \`7\`, \`8\`, or \`23\`.

The script writes PNG, PDF, and SVG output files to \`output/\` by default.

## Validation

\`\`\`bash
python -m unittest discover -s tests -v
\`\`\`

The tests check spherical-harmonic normalization, phase-independent integrated electromagnetic conversion, the published scalar polar-axis value, and the \(a=2\) background values reported in the paper.

Reference values used by the tests are recorded in \`reference/reference_values.json\`.

## Citation

Citation metadata is provided in \`CITATION.cff\`. The version-specific software DOI associated with the paper will be added after the archival release is created.

## License

Software in this repository is distributed under the BSD-3-Clause license unless a file explicitly states otherwise. Third-party components retain their original licenses and attribution requirements.
