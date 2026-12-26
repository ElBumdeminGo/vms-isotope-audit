# Sources, controls and scope

## Primary record

V. Waters (2025), [*VMS*](https://doi.org/10.5281/zenodo.17239587), Zenodo. The institute's [catalogue](https://vms-institute.org/theory/particle-mechanics-math-appendix/) identifies the Particle Mechanics Math Appendix as v1, 27 September 2025. We use the [deposited PDF](https://zenodo.org/records/17239587/files/Particle_Mechanics_Math_Appendix.pdf) as the reference, with page numbers counted from one. The [institute PDF](https://vms-institute.org/theory/pdf/Particle_Mechanics_Math_Appendix.pdf) retrieved on 26 December 2026 has 314,350 bytes and SHA-256

~~~text
9f4aff42412cf1c711e1ad4a152cf1af3b5a0b5e228d6f17c497bda70abc3fcb
~~~

| Location | Use |
| --- | --- |
| [p. 12, §§6.3–6.4](https://vms-institute.org/theory/pdf/Particle_Mechanics_Math_Appendix.pdf#page=12) | Identifications $a_i=K b_i$ and the four illustrative numerical coefficients. |
| [p. 18, §11.2.2 A–D](https://vms-institute.org/theory/pdf/Particle_Mechanics_Math_Appendix.pdf#page=18) | $N=A-Z$, uniform-sphere convention, four budgets and binding formula. |
| [p. 19, §11.2.2 E–H](https://vms-institute.org/theory/pdf/Particle_Mechanics_Math_Appendix.pdf#page=19) | Both displayed sensitivities at fixed ratios, proposed isotope and isobar uses, default zero microscopic term. The PDF uses approximate stationarity in F. |
| [pp. 20–21, §§11.2.3–11.2.9](https://vms-institute.org/theory/pdf/Particle_Mechanics_Math_Appendix.pdf#page=20) | Coulomb normalization, mass conversion and alternative direct scan. Part D's extensive volume term is also retained in §11.2.9. |

The test concerns the **pair of sensitivity equations** in E. A line integral is a necessary consequence of the asserted partial derivatives. The appendix need not prescribe an integration algorithm or claim that a physical reaction follows either path. The one-step sign example addresses the proposed use for proton–neutron changes across isobars.

## Two checks of the physical inputs

**Uniform sphere, §§11.2.2 B–C and 11.2.3.** Put $Q=Ze$ and $R_0=r_0 A^{1/3}$. In a uniform sphere the enclosed charge is $Q(r)=Q(r/R_0)^3$. Bringing in the shell $dQ(r)$ costs $Q(r)\,dQ(r)/(4\pi\epsilon_0 r)$. Integrating from zero to $R_0$ gives

$$
U=\frac{3 Q^2}{4\pi\epsilon_0 R_0^6}\int_0^{R_0} r^4\,dr
=\frac35\frac{Q^2}{4\pi\epsilon_0 R_0}.
$$

Thus $U=c Z^2 A^{-1/3}$ with $c=3\alpha\hbar c_{\rm light}/(5r_0)$. Its sign is negative in the binding energy. This agrees with [Feynman, Leighton and Sands, Vol. II, §8–1, Eq. 8.7](https://www.feynmanlectures.caltech.edu/II_08.html) for the continuous charge convention. We keep the appendix's $Z^2$ throughout. The two printed Coulomb derivatives are consistent.

**Mass conversion, §11.2.4.** For a bare nucleus, starting from the free proton and neutron rest energies and subtracting the energy released in assembly gives $M c_{\rm light}^2 = Zm_p c_{\rm light}^2+(A-Z)m_n c_{\rm light}^2-B$. Moving the nuclear energy to the other side gives the mass defect times $c_{\rm light}^2$, in agreement with [OpenStax, University Physics Vol. 3, §10.2, Eqs. 10.4–10.5](https://openstax.org/books/university-physics-volume-3/pages/10-2-nuclear-binding-energy). In any closed loop the rest-mass terms cancel exactly. They cannot absorb the discrepancy in the slopes.

## Earlier analyses

Gregory Westberg, [*Missing Contributions and Printed Errors in the VMS Framework*](https://doi.org/10.5281/zenodo.23703490), §2.2, pp. 4–5, identified the derivative discrepancies and the positive lower bound for the illustrative parameter set. Section 5.2 treats the distinct issue of beta stability. See also [Westberg's consolidated reply](https://doi.org/10.5281/zenodo.25404901), §5.8, and the [institute's response](https://doi.org/10.5281/zenodo.25423456), p. 1, item 5. That response addressed the scope of an earlier entry. It supplies no decision on this calculation.

## Interpretation and reproducibility

- Using fixed coefficients follows part E. Allowing them to vary changes the differentiation problem. Adding any smooth scalar through its exact differential leaves the closed-loop test unchanged. A change to the slopes themselves can restore consistency.
- The §6.4 values are rounded illustrative constants, treated as exact decimals for reproducibility. The structural failure holds for every nonzero fixed asymmetry coefficient.
- For the separate synthetic case in verify.py, $K=15$ MeV, $(b_V,b_S,b_A,b_C)=(1,6/5,113/45,6/125)$. Its Coulomb value corresponds to $r_0=3\alpha\hbar c_{\rm light}/(5c)$. The example checks an identity, without attributing these numbers to a VMS fit.
- The programs check transcribed formulas. They cannot certify transcription, prior-art completeness, prize eligibility or physical accuracy. The measured values and stability grades in the elements table were not used.

To rebuild the note from the repository directory, run

~~~sh
python -m pip install -r requirements-paper.txt
python paper.py
~~~

The [challenge rules](https://vms-institute.org/challenge/) list a closing date of 8 August 2027 and exclude GitHub from the formal submission channels. The organizer requires a locked publication, a formal citation link, author declarations, notice by email and a time-limited response undertaking. No such undertaking is made here. Award availability and adjudication remain with the organizer.
