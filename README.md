# Coupled Electrode Geometry and Hyperbolic $\text{W}^+$ Ion Beam Envelope

This component implements the analytical geometric modeling of the **coupled Rogowski-Morin electrode assembly** and the **hyperbolic space-charge envelope** of a $\text{W}^+$ ion beam across a Bethe aperture. By solving the meridional hyperboloid trajectory across a $d = 1.6315\ \text{mm}$ inter-electrode gap, the model demonstrates clean beam focusing through the anode orifice ($r_{\text{waist}} < r_{\text{ori}}$), confirming aberration-free transmission without physical rim erosion.

## 📊 Visual Output

The script renders a high-resolution dual-panel technical figure contrasting the macroscopic field-free cavity with a micrometric zoom of the aperture waist:

* **Macroscopic Inter-Electrode Coupling (Left Panel):** Displays the full axial domain ($x \in [-3.2, 10.8]\ \text{mm}$), illustrating the Rogowski cathode nozzle exit, the asymmetric hollow anode shell ($a = 10\ \text{mm}$), and beam expansion into the internal field-free plasma trapping cavity ($\vec{E} \approx 0$).
* **Micrometric Gap & Bethe Aperture Zoom (Right Panel):** Focuses on the $d = 1.6315\ \text{mm}$ acceleration gap and Calbick lens focal plane at $P(0,0)$.
* **Hyperboloid Ion Envelope ($\text{W}^+$ Space Charge):** Plots the one-sheet hyperboloid meridional boundary ($r_w = 0.135\ \text{mm}$), proving clearance inside the Morin orifice lip ($r_{\text{ori}} = 0.2154\ \text{mm}$).
* **Asymptotic Cone of Revolution:** Overlays the dashed conical asymptotes representing the theoretical zero space-charge repulsion limit.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** 
  * *Morin hollow anode ($`x \geq 0`$):* Parametric shell profile $r_{\text{ox}}(x) = \sqrt{a^{4/3} x^{2/3} - x^2}$ axially shifted to align the orifice plane at $x = 0$.
  * *Rogowski Cathode Nozzle ($`x \leq -d`$):* Conformal equipotential profile defined by $x(\phi) = \frac{s}{\pi}(\phi + e^\phi)$ and $r(\phi) = \frac{s}{\pi}(\frac{\pi}{2} + e^\phi)$ with separation scale $s = d = 1.6315\ \text{mm}$.
  * *Hyperboloid Beam Envelope:* Evaluates $(r / r_{\text{waist}})^2 - (x / x_0)^2 = 1$, matching the beam boundary to the Rogowski nozzle exit radius ($r_{\text{rog,base}} \approx 0.932\ \text{mm}$) at $x = -d$.
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Computes 600 anode profile points, 300 cathode conformal steps, and 500 axial beam envelope coordinates to generate an equal-aspect dual-panel vector-ready plot.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
```bash
pip install numpy matplotlib
```

2. Run the computational script:
```bash
python bethe_aperture_ion_envelope.py
```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
