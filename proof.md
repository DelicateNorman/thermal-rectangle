# How many thermal settings suffice?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
*Equal contributions. Two-layer calorimetry; results for review.*

## 1. Measuring power without recovering the source

A slab generates heat at steady state. Only the thickness-averaged excess temperature is measured. The controls are the two boundary resistances. The source is unknown and fixed throughout, and the readings are exact, but each setting can be realized with a new error. We compare **full readings** of two possible slabs, using the largest ratio of indistinguishable powers as the loss.

The question is whether an absolute finite number of settings can always equal the precision of observing the entire resistance rectangle, when the total internal resistance is also unknown. This is exact equality of worst-case ambiguity, not approximation. The design is chosen in advance. Sections 2–3 give the precise formulation.

**Partial results.**

* Four corners suffice if $S_{\max}/S_{\min}\le (1+\varepsilon)/(1-\varepsilon)$, with $S$ the internal resistance and $\varepsilon$ the fractional setting tolerance.
* Four can be necessary even with $S$ known. We give rational data where every deterministic three-reading strategy, even one using feedback, has strictly greater worst-case ambiguity. There is a uniform positive gap over such strategies.
* For a larger range of $S$, two diagonal settings can strictly beat the four corners. The corner reduction does not settle the general question.

Siasiev [1] studies identifiability, matched designs with known resistances and guaranteed intervals in the presence of setting errors. Jung [2] studies sensitivity trade-offs and shared uncertainties. Neither the spread of a difference coefficient nor the smallest value of that coefficient is our criterion. Absolute levels of temperature can also constrain an unknown source.

\newpage

## 2. Model and source set

Take a unit-thickness slab with two layers in perfect thermal contact. The right layer has known thickness $\lambda\in(0,1)$ and the left thickness $1-\lambda$. Each contributes resistance $S/2$, with one unknown $S\in[S_0,S_1]$, $0<S_0\le S_1<\infty$. In the coordinate $t$ equal to the fraction of internal resistance from the right face, the thickness density is
$$
 h(t)=2\lambda\quad (0<t<1/2),\qquad
 h(t)=2(1-\lambda)\quad(1/2<t<1).
$$
The source has power per unit area $P>0$ and any probability distribution $\pi$ on $[0,1]$. Thin sheets including face limits are allowed. Write
$$
 \alpha=\tfrac14+\tfrac{\lambda}{2},\qquad
 b(t)=\int_0^1(t-v)_+h(v)\,dv,\qquad
 m=\int t\,d\pi(t),\quad B=\int b(t)\,d\pi(t).
$$
Thus $b(1)=\alpha$ and
$$
 b(t)=\lambda t^2+(1-2\lambda)(t-1/2)_+^2 .
$$
The exact moment region is
$$
 0\le m\le1,\qquad b(m)\le B\le\alpha m . \tag{1}
$$
Use convexity for necessity. For sufficiency mix a sheet at $m$ with the distribution of weights $1-m,m$ on the two faces. Strict interior points can also be realized by ordinary nonnegative densities: the point is strictly inside the triangle of these three moment vectors. Replacing each vector by its average over a sufficiently short interior interval preserves this inclusion.

With actual positive left and right resistances $X,Y$ and common ambient temperature, the mean temperature above ambient is
$$
 V(P,S,m,B;X,Y)=P\left[
 \frac{(X+\alpha S)(Y+S m)}{X+Y+S}-S B\right]. \tag{2}
$$

\newpage

## 3. Observation and the question

For a unit source at $t$ the two paths to ambient have resistances $Y+St$ and $X+S(1-t)$. Splitting the unit flux inversely to path resistances gives the temperature at $v$:
$$
 \frac{(X+S(1-\max(v,t)))(Y+S\min(v,t))}{X+Y+S}
 =\frac{(X+S(1-v))(Y+St)}{X+Y+S}-S(t-v)_+ .
$$
Average in $v$ and integrate in $t$ to get (2), as in [1, Lemma 1]. This also proves positivity. The partial derivative with respect to $X$ is
$$
 P(Y+Sm)(Y+S(1-\alpha))/(X+Y+S)^2
$$
and the derivative with respect to $Y$ is $P(X+\alpha S)(X+S(1-m))/(X+Y+S)^2$. Both are strictly positive.

Let $Q=[a,b_1]\times[c,d]\subset(0,\infty)^2$ be a nondegenerate rectangle of nominal settings $z=(x,y)$. Put $l=1-\varepsilon$, $u=1+\varepsilon$, $0<\varepsilon<1$. Actual values range independently in $[lx,ux]\times[ly,uy]$, with fresh choices at each reading. For a world $W=(P,S,m,B)$ define $V_W^s(z)=V(W;sx,sy)$. All possible readings form the closed interval
$$
 I_W(z)=[V_W^l(z),V_W^u(z)].
$$

For a nonempty $E\subseteq Q$ let $R(E)$ be the supremum of $P_H/P_L\ge1$ over two fixed worlds $H,L$ with $I_H(z)\cap I_L(z)\ne\varnothing$ at every $z\in E$. Each world keeps its own $S$ and source across settings. Readings must agree; actual resistances need not agree.

**Open question.** Is there a universal finite $k$ such that every instance admits $E\subseteq Q$ with $1\le |E|\le k$ and $R(E)=R(Q)$? If so, find the least $k$.

\newpage

## 4. Why exact attainment matters

The overlap formulation is exact. Any point of the intersection is an attainable reading for both worlds, for example by moving both actual resistances continuously from their lower to their upper values in each world. The choices at different settings need not be correlated. In particular $R(E)$ is the worst ratio of the largest to smallest power consistent with **the same complete data** on $E$. The smallest worst multiplicative factor for point estimation is $\sqrt{R(E)}$: at any fixed data take the geometric mean of the extreme feasible powers. No single estimate can do better on those two values.

One may normalize $P_L=1$ by homogeneity. The response per unit power is uniformly bounded above and away from zero for all allowed settings, resistances and moments, by compactness and positivity. Thus $P_H$ is uniformly bounded for any overlapping pair even at one setting. The constraints are closed and (1) is compact, so a maximizing pair exists. Feasible powers for any fixed attainable data on a nonempty set also have positive attained extrema, by the same bounds.

An increasing sequence of finite designs with dense union always gives $R(E_n)\downarrow R(Q)$. Indeed, take a convergent subsequence of normalized maximizing pairs. Its limit has overlap on the dense union by nestedness, then throughout the rectangle by continuity. This argument gives no finite equality or uniform bound on the number of settings.

Even without a design theorem, any fixed proposed count $k$ leads to a first-order formula over the reals for these two layers. For example, one can express the existence of $k$ settings and a continuum-feasible pair such that every pair overlapping on those settings has ratio at most the ratio of the chosen pair. All denominators are positive and (1) is piecewise polynomial. Settings may repeat. Quantifier elimination would in principle decide that fixed-count assertion even with universal instance parameters. This observation alone does not decide whether *some* finite count works.

\newpage

## 5. A sharp four-setting regime

Suppose
$$
 \frac{S_1}{S_0}\le\frac{u}{l}. \tag{3}
$$
For each ordered pair of worlds $i,j$, overlap in one direction is the inequality
$$
 F_{ij}(x,y)=V_i^l(x,y)-V_j^u(x,y)\le0 .
$$
For fixed $y$, its $x$ derivative has the form
$$
 \frac{C}{(x+y+S_i/l)^2}-\frac{D}{(x+y+S_j/u)^2},
 \qquad C,D>0
$$
by Section 3. These constants depend on the worlds and $y$, not $x$. Since $S_i/l\ge S_j/u$, the ratio of the first positive term to the second is nondecreasing in $x$. The derivative can change sign only from negative to positive, so the maximum occurs at an endpoint. The same reasoning holds for the other variable at fixed $x$. The maximum over the whole rectangle therefore occurs at a corner. Apply this in **both** orders to obtain
$$
 R(Q)=R(\text{four corners}).
$$
In fact the indistinguishable pairs of worlds are exactly the same for these two designs.

If (3) is strict, both derivative ratios are strictly increasing. On each nondegenerate coordinate segment the value at any interior point is then strictly less than the maximum of the endpoint values. Consequently, if two worlds overlap at all four corners, **both** inequalities are strict at every noncorner setting. This includes settings on the open sides.

The scale bound is on the comparison between possible worlds. Within each single world there is no change of the internal resistance when the controls are moved. Replacing both possible values by the same internal scale in a comparison could incorrectly force the corner conclusion. Section 9 gives an example.

\newpage

## 6. Rational certificate for necessity

Take
$$
 S_0=S_1=1,\quad\lambda=4/5,\quad\alpha=13/20,\quad
 \varepsilon=2/25,\qquad
 Q=[3/100,13/40]\times[1/40,14/25].
$$
Normalize $P_L=1$. Put
$$
 v=(r,p,q,D)^t=(P_H,P_H m_H,m_L,P_H B_H-B_L)^t,
 \qquad \gamma_s=\frac{sx+\alpha}{1+s(x+y)} .
$$
For sign $h=\pm1$ take $i=1-h\varepsilon,\ j=1+h\varepsilon$. The two overlap inequalities at $(x,y)$ are
$$
 h(iy\gamma_i,\gamma_i,-\gamma_j,-1)v\le h j y\gamma_j .
$$
Order the corners lexicographically (first by $x$, then by $y$) and keep the signs $(-,+,+,+)$, one per corner. Call the four resulting inequalities $M v\le b_*$.

Solve $Mv_*=b_*$ and $M^t \xi=(1,0,0,0)^t$. The two solves are nonsingular and give, to help identify the certificate,
$$
 \begin{aligned}
 v_*&\simeq(1.208507,\ 0.764711,\ 0.620325,\ 0.0986755)^t,\\
 \xi&\simeq(12.26772,\ 1.07669,\ 8.08830,\ 3.10274)^t .
 \end{aligned}
$$
In particular $\xi>0$ and every admissible pair satisfies
$$
 r\le \xi^t b_*=\frac{28532918492744589}{23610064404747761}=:r_*.
$$
For $v=v_*$ take $B_L=17/50$ and $B_H=(D+B_L)/r$. Both moment pairs are strictly inside (1), and the four omitted inequalities are strict. Hence $r_*$ is attained and equals $R(Q)$ by Section 5. The file **verify.py** checks these facts with fractions from the defining systems, without using rounded input values.

\newpage

## 7. What changes if one setting is missing?

At the maximizing pair of Section 6 let $Y_*(z)$ be the midpoint of the intersection of its two intervals at $z$. This is a continuous positive function, strictly inside both intervals away from the corners. At each corner the intervals touch in just one reading. In the same order as Section 6 those readings are approximately
$$
 (0.074922,\ 0.170643,\ 0.130227,\ 0.287032).
$$
They are pairwise distinct, checked exactly. The intersections away from the corners have positive length since the individual intervals have positive length and both comparisons are strict.

Fix a missing corner $j$. Let $g^{(j)}$ have entry 64 at $j$ and $-1$ in the other three places. Perturb
$$
 v_\delta=v_*+\delta M^{-1}g^{(j)},\qquad \delta>0 .
$$
The increase of the first coordinate is $\delta\,\xi^t g^{(j)}>0$ for each $j$ (the smallest component of $\xi$ exceeds one and their sum is below 25). Keep $B_L$ fixed as in Section 6 and recover the other moments from the perturbed vector. For small enough $\delta$ they remain strictly admissible. The retained inequalities at all corners other than $j$ are now strict, while all previously strict inequalities at any fixed finite list of settings remain strict for sufficiently small $\delta$.

Consequently any finite design missing even one corner has strictly greater ambiguity than $r_*$. In particular it is not enough to move a point arbitrarily close to that corner. This argument alone would not establish the assertion about adaptive readings: a different pair of worlds could produce different data and thereby change the future settings. We handle this issue next.

\newpage

## 8. Feedback cannot always save a measurement

Allow any deterministic strategy choosing its next nominal point from the previous readings. For each ordered triple $z_1,z_2,z_3$ in $Q$, we will realize the values $Y_*(z_1),Y_*(z_2)$ strictly inside both worlds' intervals at those two settings, with strict interval overlap at $z_3$ and power ratio greater than $r_*$. Repetitions are allowed.

Choose a corner missing from the triple and perturb as in Section 7. At each distinct corner among $z_1,z_2$ use the midpoint of the new intersection as a provisional reading. These one or two readings (if present) tend to their respective old values as $\delta\downarrow0$.

There is a common affine change $y\mapsto a y+b$, $a>0$, tending to the identity, sending these provisional readings to the old values exactly. For two corners this follows from their distinct old readings, for one use translation, and for none use the identity. Implement the change on **every interval** of both worlds, separately for each world, by
$$
 P\mapsto aP,\qquad B\mapsto B-\frac{b}{a P S},
$$
where $P$ on the right is the pre-change power. Equation (2) verifies the change and the interior moment conditions allow it for small $\delta$. The ratio is unaltered. At any noncorner among the first two points the old reading remains strictly feasible by continuity. Strict overlap at the third is preserved by the common affine map.

Now keep these two adjusted worlds fixed. The strict properties persist in a neighborhood of the triple, using continuity of $Y_*$. Compactness of $Q^3$ gives finitely many such neighborhoods, hence a uniform gap above $r_*$ by taking the smallest of their positive ratio improvements.

To apply this, feed the strategy the first two values of $Y_*$ at the points it chooses. This fixes the third setting. Select the worlds just proved to exist for this triple and any common third reading. The entire transcript is consistent with both worlds. No continuity of the strategy is assumed. Stopping earlier cannot help since redundant measurements can be appended.

\newpage

## 9. A larger uncertainty range defeats the corners

Set
$$
 \lambda=\alpha=1/2,\quad S\in[1,2],\quad\varepsilon=1/25,\quad
 Q=[1/25,3/2]\times[1/6,2/5].
$$
At these parameters $b(t)=t^2/2$. Consider the two fixed worlds in the order $(P,S,m,B)$:
$$
 H=(5/4,1,4/5,9/25),\qquad L=(1,2,83/100,48/125).
$$
They are strictly inside the moment bounds. Substitution at the four corners gives a minimum slack over the eight inequalities of
$$
 \min_{z\ \mathrm{corner}}\min\{V_L^u(z)-V_H^l(z), V_H^u(z)-V_L^l(z)\}
 =\frac{1107203}{1564986000}>0 .
$$
Thus the corner ambiguity is at least $5/4$.

For a diagonal setting $(z,z)$ the response with equal actual resistances $sz$ is
$$
 V_W^s(z,z)=P\left[\frac{sz}{2}+S(m/2-B)\right] .
$$
The interval endpoints are still exact even though the two controls have independent errors. Use just the two diagonal settings with $z_1=1/6$, $z_2=2/5$. For any world the difference of readings from second minus first is between
$$
 P(l z_2-u z_1)/2\quad\text{and}\quad P(u z_2-l z_1)/2.
$$
The lower coefficient is positive. For any two worlds producing the same readings this confines their power ratio, hence
$$
 R(Q)\le R(\{(z_i,z_i):i=1,2\})\le
 \frac{u z_2-l z_1}{l z_2-u z_1}=\frac{96}{79}<\frac54 .
$$
This is a failure of the *locations*, not a lower bound of five on the number of necessary settings.

\newpage

## 10. Four tests at a fixed hypothetical ratio

A different four-point argument works at **any** resistance uncertainty level once $r\ge1$ and the two internal resistances $S_H,S_L$ are specified. Normalize $P_L=1$. Consider the three unknowns
$$
 m_H,\quad m_L,\quad C=rS_H B_H-S_L B_L .
$$
By (1) their feasible ambient set $K$ is compact and convex: it is a linear image of the product of the two moment regions. At any nominal setting both overlap inequalities are affine in the three unknowns. Intersect the two half-spaces with $K$ to get a compact convex set $K_z$.

If overlap is impossible on $Q$ for this triple $(r,S_H,S_L)$, it is impossible on a subset of at most four settings. Indeed compactness first gives a finite subfamily of the $K_z$ with empty intersection. In a minimal such family choose for each index a point belonging to all the other sets. If there were at least five sets, the chosen points would have an affine dependence. Splitting its coefficients by sign and normalizing the two parts produces a point in the convex hull of each of two disjoint lists of indices. For any given set at least one of the lists omits its index, so this point belongs to that set by convexity. This contradicts emptiness.

This form of Helly's argument gives a short certificate against each excluded hypothesis. It does not imply that **the same four settings** work simultaneously against every larger ratio and every ordered pair of scales. In the open problem the settings must be fixed before either scale is known. Even a proof that four can fail in general would leave the question of a larger universal finite number.

\newpage

## 11. Checks and related work

The rational check in **verify.py** constructs the active four rows, solves for the two vectors in Section 6 by elimination, checks the unused rows and the moment conditions, verifies the four improvements at $\delta=10^{-8}$ for the retained corners, and verifies the eight strict slacks and diagonal upper bound in Section 9. The common-shift and compactness argument of Section 8 is analytical, with no numerical lower estimate for its uniform gap.

For an independent verification of (2), **network.py** uses nodes at $0,m,1/2,1$ in resistance coordinates, sorted and deduplicated. Each interior edge of length $\Delta$ in that coordinate has conductance $1/(S\Delta)$. The right and left ends have conductances $1/Y$ and $1/X$ to ambient. Solve these network equations for sheets at $0,m,1$. The mean is given exactly by trapezoids weighted by the physical thickness of the segments: the temperature is affine between nodes. The three positive sheet weights are obtained by matching total mass, mean and the integrated positive-part moment. The two examples give 32 exact comparisons of endpoints.

**Sources.**

1. A. Siasiev, [Identifiability of integrated internal heat generation and optimal experimental design in multilayer slabs](https://arxiv.org/abs/2612.34611v1) (21 December 2026). See Lemma 1, Theorems 2–4, and the scope and open directions in the conclusions.
2. H. C. Jung, [Three-Point Symmetric Design, Robustness Trade-Offs, and Shared Internal-Resistance Uncertainty for Integrated Heat Generation in Multilayer Slabs](https://doi.org/10.5281/zenodo.25653391), version 1.0.1 (26 December 2026). See Theorems 1–3, Proposition 4 and the open questions on page 6.

We use the common physical model but pose our own question about the number of nominal settings for the full-data ambiguity ratio. In particular, the comparison is between fixed possible worlds over all readings. It is not an optimization of the two extrema of a two-experiment sensitivity interval.
