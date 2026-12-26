# Can the two VMS nuclear slopes describe one binding energy?

**No.** A nucleus has one binding energy at a given mass number $A$ and proton number $Z$ in the model. Using the two slopes printed in the [Particle Mechanics Math Appendix, §11.2.2 E](https://vms-institute.org/theory/pdf/Particle_Mechanics_Math_Appendix.pdf#page=19), the energy change from iron-64 to cobalt-65 depends on which coordinate changes first. The difference is **0.331788 MeV** with the appendix's illustrative constants. Differentiating the stated energy correctly restores agreement.

[Read the research note (PDF)](binding.pdf) · [Check the calculation](loop.py) · [Sources and independent checks](SOURCES.md)

![Two paths from iron-64 to cobalt-65 give different changes under the printed slopes. The corrected slopes agree with direct subtraction.](routes.svg)

This is a mathematical consistency test for the [VMS Institute's open challenge](https://vms-institute.org/challenge/). The institute advertises a $50,000 reward. This repository is an independent analysis. The challenge requires a separate locked publication and review. No prize determination or experimental discovery is claimed.

**Prior work.** [Gregory Westberg, §2.2, Proposition 2.3 and Remark 2.4](https://doi.org/10.5281/zenodo.23703490) already identified the derivative errors and ruled out a stationary point for the illustrative coefficients. This note asks a further question. Could *any* binding-energy function give both printed slopes? We give a closed-loop obstruction, a sharp bound on the smallest possible correction across seven transitions, and an example in which the sign of a full one-step change reverses. No priority claim is made.

## 1. What is being tested?

V. Waters, [*VMS* (2025)](https://doi.org/10.5281/zenodo.17239587), Particle Mechanics Math Appendix v1, 27 September 2025, pp. 18–19, §11.2.2 A, D, E and H. In the smooth approximation hold the four coefficients $(v,s,q,c)=K(b_V,b_S,b_A,b_C)$ fixed, take the default microscopic correction to be zero, and set $N=A-Z$. Write $x=(A-2Z)/A$. Part D gives

$$
B(A,Z)=vA-sA^{2/3}-q\frac{(A-2Z)^2}{A}-c\frac{Z^2}{A^{1/3}}.
$$

Part E presents the following pair as the partial derivatives of $B$ in $A$ and $Z$, respectively.

$$
P=v-\frac{2s}{3A^{1/3}}+qx^2+\frac{cZ^2}{3A^{4/3}},
\qquad R=-2qx-\frac{2cZ}{A^{1/3}}.
$$

The problem is that $N$ varies when either independent coordinate changes. Expanding the asymmetry term as $-qA+4qZ-4qZ^2/A$ gives the repair

$$
B_A=P-2qx,\qquad B_Z=R+6qx.
$$

Every numerical example below uses the §6.4 **illustrative cross-check** $(v,s,q,c)=(15.8,18.3,23,0.71)$ MeV unless explicitly marked synthetic. These are model calculations with the displayed decimals, without a fit. They do not estimate measured nuclear energies, decay rates or experimental uncertainties.

## 2. Two paths and an obstruction independent of calibration

For a gradient, the mixed derivatives must agree. Here

$$
\partial_A R-\partial_Z P=\frac{4q(A-3Z)}{A^2}.
$$

The Coulomb terms cancel, and any smooth scalar correction added through both its partial derivatives also cancels. When $q\ne0$ the right side cannot vanish on any open region with $A>0$. No change of the underlying scalar energy alone can yield both printed slopes.

For a unit square with lower left corner $(a,z)$, integrate counterclockwise with $A$ horizontal and $Z$ vertical. Green's theorem gives

$$
L_z(a)=\oint(P\,dA+R\,dZ)
=4q\left[\log\frac{a+1}{a}-\frac{3(z+1/2)}{a(a+1)}\right].
$$

For $a=64,\ z=26$ the integrand is strictly negative everywhere in the square for $q>0$. Equivalently, subtract the two routes below. Both paths test the derivative identities using continuous variables. Neither requires a physical reaction sequence.

| Route from $(64,26)$ to $(65,27)$ | Printed change (MeV) | Corrected change (MeV) |
| --- | ---: | ---: |
| Increase $A$ first, via iron-65 | −3.610924570 | +12.952012701 |
| Increase $Z$ first, via cobalt-64 | −3.279136654 | +12.952012701 |
| Direct endpoint subtraction from D | | +12.952012701 |

Even without a logarithm, two adjacent unit squares satisfy

$$
L_{z+1}(a)-L_z(a)=-\frac{12q}{a(a+1)}.
$$

Thus at least one loop fails for every such pair when $q\ne0$, even if one loop happens to close.

## 3. A sharp lower bound on the required changes

Take the two squares with $a=64$ and $z=26,27$. They have six vertices and seven distinct edges. Let $d_e$ be the printed line integral along edge $e$. How small can the largest error $|d_e-(U_{\rm end}-U_{\rm start})|$ be, allowing **arbitrary** real energies $U$ on the six vertices?

Write $L_0=L_{26}(64)$ and $L_1=L_{27}(64)$. On the six outside edges the energy differences telescope to zero. Since the printed integrals add to $L_0+L_1$, at least one error has magnitude at least $|L_0+L_1|/6$.

This bound is attained. Subtract $r=(L_0+L_1)/6$ from each outer integral in counterclockwise orientation. Subtract $h=(L_0-L_1)/2$ on the shared edge oriented as in the lower loop, and use the opposite sign in the upper loop. The residual sums are $3r+h=L_0$ and $3r-h=L_1$. Both repaired loops therefore close. Assigning a value at one vertex and summing the repaired edges now defines a single-valued $U$, since these loops generate every cycle. Here $h=69/2080$ MeV, smaller in magnitude than $r$.

**Minimum possible worst edge error: 0.121653664179 MeV** (rounded). This is a bound on integrated edge changes for this grid. It is independent of the chosen zero of energy.

## 4. The sign reverses on a single isobaric move

Part E explicitly proposes using the $Z$ slope to study changes between nuclei of equal $A$. At $A=64$, changing $Z$ from 26 to 27, the volume and surface terms cancel. The Coulomb contribution is $-53c/4$ on both sides. Since $R$ is affine in $Z$, its integral over this interval is exactly its midpoint value.

$$
\begin{aligned}
B(64,27)-B(64,26)&=\frac{44q}{64}-\frac{53c}{4}=+6.405\ \mathrm{MeV},\\
\int_{26}^{27}R(64,Z)\,dZ&=-\frac{22q}{64}-\frac{53c}{4}=-17.31375\ \mathrm{MeV}.
\end{aligned}
$$

The direct change is positive whenever $11q>212c$ for positive coefficients. The printed integral is negative throughout that regime. Even the pointwise slopes have opposite signs across this entire step for the §6.4 values. Thus the disagreement does not depend on treating a derivative as a finite difference.

## 5. Consequence for the fixed-Z isotope search

Part F uses $P$ to seek a stationary point of total binding at fixed $Z$. Subtraction gives a coefficient-independent test for nonnegative $s,q,c$ and zero microscopic correction.

$$
P-\frac{B}{A}=\frac{s}{3A^{1/3}}+2qx^2+\frac{4cZ^2}{3A^{4/3}}\ge0.
$$

Whenever $B>0$, the printed value is bounded away from zero by the binding per nucleon at that point. The [exact check](verify.py) also constructs a **synthetic** case with $(v,s,q,c)=(15,18,113/3,18/25)$ MeV and $Z=50$. It has a strict interior maximum of $B$ at $A=125$ on $[124,126]$, where $B/A=526/75$ MeV and $P=226/15$ MeV. The printed value exceeds 12 MeV on the whole interval.

The direct scan in §§11.2.6 and 11.2.8 can evaluate D without using E. Its outputs are outside this claim. A real isotope's stability also depends on the reactions available to it.

## Reproduce

Python 3.9 or later suffices for the checks. They need no packages, network connection or input files.

~~~sh
python loop.py
python verify.py
python -m unittest -v
~~~

[loop.py](loop.py) uses exact fractions for the one-step comparison and bounds the logarithm by a rational series with an explicit tail. Separate numerical quadrature integrates the full printed and corrected slopes. [verify.py](verify.py) differentiates Laurent polynomials with $t=A^{1/3}$ and proves the synthetic example by exact inequalities. [The tests](test_loop.py) include a zero-asymmetry control and a smooth perturbation.

The optional PDF build uses [paper.py](paper.py) and [requirements-paper.txt](requirements-paper.txt). All inputs, source locations and limits are listed in [SOURCES.md](SOURCES.md).

**AI disclosure.** OpenAI Codex performed the literature search, algebra, programming, numerical checks, figure preparation and writing. This work has not undergone independent human peer review.
