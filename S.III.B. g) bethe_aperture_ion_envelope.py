import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# 1. REAL MANUSCRIPT PARAMETERS (mm)
# =============================================================================
d_gap = 1.6315       # Inter-electrode gap (mm)
a_asym = 10.0          # Asymmetric surface longitudinal scale constant (mm)
r_ori = 0.2154       # Orifice radius of the asymmetric anode (diameter = 0.431 mm)
s_rog = d_gap        # Rogowski design separation scale (mm)

# =============================================================================
# 2. INITIAL ANODE: ASYMMETRIC HOLLOW ELECTRODE PROFILE (x >= 0, Orifice centered at P(0,0))
# =============================================================================
x_asym = np.linspace(1e-5, a_asym - 1e-7, 600)
r_asym = np.sqrt(np.maximum(0, (a_asym**(4/3)) * (x_asym**(2/3)) - x_asym**2))
# Shift x so that the orifice plane (r = r_ori) sits exactly at x = 0
x_asym_shifted = x_asym - x_asym[0]

# =============================================================================
# 3. INITIAL CATHODE: ROGOWSKI NOZZLE PROFILE (x <= -d_gap)
# =============================================================================
phi_vals = np.linspace(-1.5, 1.35, 300)
x_rog_raw = (s_rog / np.pi) * (phi_vals + np.exp(phi_vals))
r_rog = (s_rog / np.pi) * (np.pi / 2 + np.exp(phi_vals))
# Align nozzle front plane at x = -d_gap
x_rog = -(x_rog_raw - x_rog_raw[0]) - d_gap
r_rog_base = r_rog[0]  # Radius at nozzle exit (~0.932 mm)

# =============================================================================
# 4. ION BEAM ENVELOPE: HYPERBOLOID OF REVOLUTION & ASYMPTOTIC CONE
# =============================================================================
# Beam waist (hyperbola vertex) at Point P (x = 0) smaller than orifice radius
r_waist = 0.135  # mm (< r_ori = 0.2154 mm, clean passage without rim erosion)
# Solve hyperbola parameter x_0 so envelope matches Rogowski exit at x = -d_gap
x0_hyp = d_gap / np.sqrt((r_rog_base / r_waist)**2 - 1.0)

# Axial domain from Rogowski exit (-d_gap) into asymmetric hollow cavity (+3.2 mm)
x_beam = np.linspace(-d_gap, 3.2, 500)
# One-sheet hyperboloid meridional curve: (r / r_waist)^2 - (x / x0_hyp)^2 = 1
r_hyp = r_waist * np.sqrt(1.0 + (x_beam / x0_hyp)**2)
# Conical surface of revolution (asymptotes: zero space-charge limit)
r_cone = (r_waist / x0_hyp) * np.abs(x_beam)

# =============================================================================
# 5. DUAL-PANEL TECHNICAL FIGURE (FULL GEOMETRY + ORIFICE WAIST ZOOM)
# =============================================================================
plt.rcParams['savefig.dpi'] = 300
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.8), dpi=100)
fig.suptitle("Coupled Electrode Geometry and Hyperbolic $W^+$ Ion Beam Envelope Across Bethe Aperture $P$",
             fontsize=12.5, fontweight='bold', y=0.97)

for ax in (ax1, ax2):
    # Plot Asymmetric Anode (upper & lower shell)
    ax.plot(x_asym_shifted, r_asym, 'k-', lw=2.4, label='Asymmetric Anode Shell ($a = 10$ mm)')
    ax.plot(x_asym_shifted, -r_asym, 'k-', lw=2.4)
    
    # Plot Rogowski Cathode (upper & lower nozzle)
    ax.plot(x_rog, r_rog, color='#1d3557', lw=2.4, label='Rogowski Cathode Nozzle')
    ax.plot(x_rog, -r_rog, color='#1d3557', lw=2.4)
    ax.plot([x_rog[0], x_rog[0]], [-r_rog_base, r_rog_base], color='#1d3557', lw=1.5, ls='-')

    # Shaded Ion Cloud (Hyperboloid of Revolution)
    ax.fill_between(x_beam, -r_hyp, r_hyp, color='#e76f51', alpha=0.18,
                    label='Hyperboloid Ion Envelope ($W^+$ Space Charge)')
    ax.plot(x_beam, r_hyp, color='#d62828', lw=2.0)
    ax.plot(x_beam, -r_hyp, color='#d62828', lw=2.0)

    # Conical Surface of Revolution (Asymptotes)
    ax.plot(x_beam, r_cone, color='#2a9d8f', lw=1.4, ls='--',
            label='Asymptotic Cone of Revolution (Zero-Repulsion Limit)')
    ax.plot(x_beam, -r_cone, color='#2a9d8f', lw=1.4, ls='--')

    # Point P (Geometric Focus / Aperture Center)
    ax.scatter([0], [0], color='black', s=45, zorder=8)
    ax.axhline(0, color='gray', lw=0.8, ls=':')
    ax.grid(True, linestyle=':', alpha=0.5)

# --- PANEL 1: MACROSCOPIC VIEW ---
ax1.set_title("Full Inter-Electrode Coupling & Internal Cavity Expansion", fontsize=10.5, fontweight='bold')
ax1.set_xlabel("Axial Coordinate $x$ (mm)", fontsize=10)
ax1.set_ylabel("Transverse Radius $r$ (mm)", fontsize=10)
ax1.set_xlim(-3.2, 10.8)
ax1.set_ylim(-6.8, 6.8)
ax1.set_aspect('equal', adjustable='box')
ax1.annotate('Point $P$\n(Aperture Center)', xy=(0, 0), xytext=(0.3, -2.3),
             arrowprops=dict(arrowstyle='->', color='black', lw=1.1),
             fontsize=8.5, fontweight='bold')
ax1.annotate('Field-Free Cavity\n($\\vec{E} \\approx 0$, Plasma Trapping)', xy=(2.6, 0.3), xytext=(3.8, 2.6),
             arrowprops=dict(arrowstyle='->', color='#d62828', lw=1.1),
             fontsize=8.5, color='#9b2226', fontweight='bold')
ax1.legend(loc='lower right', fontsize=8.5, framealpha=0.95)

# --- PANEL 2: MICROMETRIC ZOOM ON GAP & BETHE APERTURE ---
ax2.set_title("Zoom: Gap $d = 1.6315$ mm, Calbick Lens & Beam Waist at $P$", fontsize=10.5, fontweight='bold')
ax2.set_xlabel("Axial Coordinate $x$ (mm)", fontsize=10)
ax2.set_ylabel("Transverse Radius $r$ (mm)", fontsize=10)
ax2.set_xlim(-2.0, 1.2)
ax2.set_ylim(-1.25, 1.25)
ax2.set_aspect('equal', adjustable='box')

# Orifice lip markers
ax2.scatter([0, 0], [r_ori, -r_ori], color='purple', s=50, zorder=9)
ax2.annotate(f'Orifice Lip\n($r_{{ori}} = {r_ori:.3f}$ mm)', xy=(0, r_ori), xytext=(0.25, 0.62),
             arrowprops=dict(arrowstyle='->', color='purple', lw=1.1),
             fontsize=8.5, color='purple', fontweight='bold')

# Beam waist annotation
ax2.annotate('', xy=(0, -r_waist), xytext=(0, r_waist),
             arrowprops=dict(arrowstyle='<->', color='#d62828', lw=1.3))
ax2.text(0.15, 0.07, f'Beam Waist\n$r_w = {r_waist:.3f}$ mm', color='#d62828',
         fontsize=8.5, fontweight='bold', va='top')

# Gap dimension d = 1.6315 mm
ax2.annotate('', xy=(-d_gap, -1.05), xytext=(0, -1.05),
             arrowprops=dict(arrowstyle='<->', color='black', lw=1.2))
ax2.text(-d_gap / 2, -1.18, f'Gap $d = {d_gap}$ mm', ha='center', fontsize=8.5, fontweight='bold')

plt.tight_layout()
plt.show()
