# Composite Exchange and Force Readings

*Common motion, signed transfer and unresolved interiors*

**Serdar Yaman** · [ORCID 0009-0005-8060-5126](https://orcid.org/0009-0005-8060-5126)

The Mathematics of Relational Organisation · Volume VIII · Review edition · December 2026

© 2026 Serdar Yaman. All rights reserved.

Manuscript DOI [10.5281/zenodo.25243817](https://doi.org/10.5281/zenodo.25243817)

## Abstract

Two composites can agree in their separate states, joint spectrum and correlation cost and still respond at different rates. We reduce a matched exchange to its boundary action, identify the information needed for uninterrupted prediction and test what changes when partners are replaced. The same exchange gives common approach, signed transfer and a scalar oscillation. A separately controlled experiment compares two receivers coupled to one source. We end by relating the exchange rate to a clock reading under a specified alignment.

## Question and prerequisites

Prepare a mark on one shell and leave the two interiors unresolved. What must a reader know to predict the mark on the other shell? What further data would allow a restart from an intermediate record?

Volume III [1] supplies the fixed-cut balance [1, Theorem 1.23] and the matched exchange [1, Definition 4.8]. Volume IV [2] gives the geometry of a receiving test in [2, Theorem 1.14]. The comparison at a restart uses the fresh contacts of Volume V [3] as specified in [3, Proposition 3.7]. Volume VII [4] supplies the protected core in [4, Proposition 2.5], the occupied sectors in [4, Theorem 4.4] and the binding and return tests in [4, Construction 5.3] and [4, Proposition 5.4].

Each state is normalised with the own trace of its algebra. In matched coordinates the normalised exchange is the ordinary swap. Its native angle follows from the two weights of the exchange involution by [1, Lemma 1.26]. The clock in the comparison experiment has its own stated coupling and outcomes.

A mass reading, when used here, summarises the persistence and response of an organisation under a specified probe. Converting a cost, frequency or change of a reading to a measured mass requires a calibrated map and a class on which that map is valid.

## 1. One exchange with unresolved interiors

We first retain the whole state, then trace out the interiors. This order of operations is essential when predicting a second portion of the same encounter.

### 1.1 What the boundaries retain

In [1, Proposition 4.9] each side was described as a whole. Suppose each side now has an interior and a binary or larger readable part. Call these the *core* and the *shell*. The shell is an accessible factor in the chosen cut. A further restriction to its spectral algebra may discard some of the tests used below.

Match the two cores and match the two shells. In the order core pair, shell pair, the exchange of the two complete systems is $G=V\otimes S$, where $V$ exchanges the cores and $S$ exchanges the shells. Thus one ordinary exchange crosses the cut. Its definition contains no instruction about which internal structures to protect, which signs to compare or which response to record.

**Theorem 1.1 (Exchange with unresolved interiors).** Let the input be $\Gamma\otimes\sigma$ in this order. The two cores can be correlated with one another, as can the two shells. Independence is imposed between the pairs. Put
$$
 r=\operatorname{Tr}(\Gamma V),\qquad z=\operatorname{Tr}(\sigma S),\qquad
 s=rz,\qquad \Delta(s)=\log\frac{1+s}{1-s}.
$$
On $|s|<1$ put $u=\cos(t\Delta(s)/2)$ and $w=\sin(t\Delta(s)/2)$. After one uninterrupted intrinsic act of $\operatorname{alg}(I,G)$ the complete shell state is
$$
 \boxed{\sigma_t=u^2\sigma+w^2S\sigma S+i r u w[S,\sigma].}
$$
Replacing $r$ by $-r$ leaves this entire family of states unchanged. At $|s|=1$ use the stationary action. In particular the sign ambiguity persists at the endpoints.

*Proof.* The exchange expectation factors as $rz$. Its two own probabilities are $(1\pm s)/2$, independently of the ambient ranks. In this family the reference cost and slope are
$$
 c(s)=\log 2+\sum_{\pm}\frac{1\pm s}{2}\log\frac{1\pm s}{2},
 \qquad c'(s)=\Delta(s)/2.
$$
[1, Lemma 1.26] gives $uI+iwG$ up to phase. The expectation of $G$ stays fixed, so recomputation gives the same gap throughout the act. Expand the conjugation and trace out the cores. The two diagonal terms have multipliers $\operatorname{Tr}\Gamma=\operatorname{Tr}(V\Gamma V)=1$. The two cross terms both acquire $\operatorname{Tr}(V\Gamma)=r$. This proves the formula. Reversing $r$ reverses $w$ and leaves $u$ and $rw$ fixed. At a sharp exchange [1, Lemma 1.26] applies directly. $\square$

The core enters twice. Its exchange expectation changes the rate and also the contrast of the commutator term. When the shells are the only factors, set $r=1$ to recover ordinary partial exchange, including [1, Proposition 4.9]. At $r=0$ the logarithmic gap vanishes even for a marked shell. For a fixed angle the displayed reduction is a mixture of conjugations by $uI\pm iwS$ with weights $(1\pm r)/2$. Varying the input can change the angle through $z$.

The complete unitary preserves the balance of [1, Theorem 1.23]. The family derivative above compares preparations with different exchange weights. No cost of this family is spent along its own trajectory. We next ask what can be recovered from a shell record and whether that record suffices to restart the exchange.

### 1.2 Recovering the exchange rate from one mark

For Theorem 1.1 the gap is recomputed on the input. The criterion for recovery on equal reports can nevertheless be solved exactly. Allow the same shell probes for each candidate core state, with the same matching and native extent convention. The target consists of the shell laws at all individual extents, each on a newly prepared copy. There is no intervening registration.

**Proposition 1.2 (A complete record for uninterrupted exchange).** Two initial core states give the same target for every initial shell pair if and only if their absolute core exchange expectations $|r|$ agree, provided the matched shells have capacity at least two. A single binary test probability at any one fixed $0<t_*\le1$ determines this equivalence class when binary shells are available.

*Proof.* Sufficiency follows from Theorem 1.1, including at a sharp exchange. For necessity use matched two-dimensional subspaces, invariant as a pair under exchange. On these take binary shells $A,B$ with states $I/2$ and $(I+xX)/2$, respectively, where $X$ is the Pauli matrix and $0<x\le1$ is fixed. With $z=1/2$ the swap identity $\operatorname{Tr}_A[S(A_0\otimes B_0)]=A_0B_0$ makes the commutator term vanish on the second shell. Write $X_B(t)$ for the mean of its fixed $X$ reading. Then
$$
 \frac{X_B(t)}{x}=\cos^2\!\left(t\,\operatorname{atanh}(r/2)\right),\qquad
 |r|=2\tanh\!\left(\frac{\arccos\sqrt{X_B(t_*)/x}}{t_*}\right).
$$
Indeed $t_*\operatorname{atanh}(|r|/2)\le(\log 3)/2<\pi/2$, so the inversion is single-valued. The probability of $+1$ fixes the mean. Equivalently $|r|=2\tanh\sqrt{-X_B''(0)/(2x)}$. $\square$

There are two different quantifiers in Proposition 1.2. A single chosen preparation suffices to separate the classes. Once separated, the class predicts every allowed shell preparation. A blank pair would fail to do this. A probability is a property of the prepared trials, and a single realised bit does not determine it. The first decreasing branch gives an immediate error rule. Intersect a measured interval for $X_B(t_*)/x$ with the attainable range and invert the endpoints in reverse order. An empty intersection rejects the specified preparation and readout together.

The inferred quantity is nonlinear in the state. The input dependence of the implementation is the one discussed in [2, Theorem 4.7] and [2, Proposition 4.8]. In Construction 4.4 we shall exhibit two cores that agree on every separate inventory and on their total correlation, yet are separated by this test.

### 1.3 Keeping or replacing the interiors

[3, Proposition 3.7] makes freshness an explicit resource. We can now remove it in a controlled comparison in which even the gap at the second contact stays the same. Start as in Theorem 1.1. Evolve for extent $t$, without recording either shell, and compare two continuations of extent $t$. Keep the original cores in the first. In the second, let the same shells meet a fresh pair prepared independently in $\Gamma$, with the same matching. Include the old cores in the complete account.

**Proposition 1.3 (Keeping or replacing an interior).** Write $P_\pm^S=(I\pm S)/2$ and $\phi=t\Delta(s)$ on $|s|<1$. For one contact the diagonal blocks of the two-shell state in this splitting stay fixed. The block $P_+^S\sigma P_-^S$ is multiplied by
$$
 m(t)=\cos\phi+i r\sin\phi.
$$
Keeping the cores gives multiplier $m(2t)$ on the initial block. Replacing them gives $m(t)^2$. Their difference is
$$
 m(2t)-m(t)^2=-(1-r^2)\sin^2\phi.
$$
Thus the complete shell answers agree exactly when the initial block vanishes, $|r|=1$ or $\sin\phi=0$.

*Proof.* Compress Theorem 1.1 on both sides by the indicated projections. On opposite blocks the multiplier is $u^2-w^2+2iruw$. On equal blocks it is $u^2+w^2$. In particular $z$ stays fixed. The fresh pair restores the factorisation required by Theorem 1.1 with this same $z$, so the second gap is identical. The retained case instead uses the composition rule of [1, Proposition 1.25] on the full stage. The double-angle formulas give the difference. The other off-diagonal block is the adjoint. $\square$

For the marked binary preparation of Proposition 1.2 the mean divided by $x$ is $(1+\operatorname{Re}m)/2$. At $\phi=\pi/2$ both alternatives have the same intermediate shell state. At the end the retained case has $X_B=0$ and the replacement has $X_B=x(1-r^2)/2$. At $r=3/4$ the latter is $7x/32$.

To see the correlation with the old pair at $\phi=\pi/2$, put $O=Y_AZ_B$. In the sector $V=q$, $q=\pm1$, the shell unitary is $U_q=(I+iqS)/\sqrt2$ up to phase. The Pauli identity $2S=I+X_AX_B+Y_AY_B+Z_AZ_B$ gives $i[O,S]=X_B-X_A$, hence
$$
 U_q^* O U_q=\tfrac12\bigl(O+SOS+q(X_B-X_A)\bigr).
$$
The first two terms have zero initial mean, so the sector mean is $qx/2$. Averaging with weights $(1+qr)/2$ gives
$$
 \operatorname{Cov}(V,Y_AZ_B)=\frac{x}{2}(1-r^2).
$$
For $r=3/4$ and $x=1/2$ this is $7/64$. The calculation requires no intermediate measurement. Appending an independent pair leaves this covariance unchanged. Just before the second contact the corresponding covariance with the fresh pair is zero. The old pair leaves the acting cut and remains in the complete account of [1, Theorem 1.23].

Consequently Proposition 1.2 identifies the uninterrupted curve from the original preparation. To restart from an intermediate shell state one also needs to know what is done with the old cores. This is the distinction between recovering a reading and updating it under reported acts.

## 2. Work, common approach and signed transfer

The reduced law gives an observable transfer. To compare it with work, specify which reference is held fixed as the state varies. Opposite orientations then separate a common approach from a signed local change.

### 2.1 Work, balance and the choice of a reading

One encounter will connect the questions developed in this chapter. Take the matched composite exchange of Theorem 1.1. As a reader of the two shells, one can compare how close their states become and how an oriented reading changes. As a reader of the interior, one can ask which structures persist. As a reader allowed only separate inventories, one can ask how far those inventories determine the shell response. We shall vary the record while keeping the action fixed. Changing the acting cut, as in [4, Proposition 2.4], will serve as a control.

An intrinsic act can change the readings on its specified stage, a restriction discards inaccessible distinctions, and a conditional reading selects one member of an ensemble. Their cost accounts have different meanings. Mechanics requires keeping these meanings distinct while comparing the same system before and after an encounter.

On a fixed tensor cut, [1, Theorem 1.23] preserves the combined local and correlation account. A marginal cost decrease can be balanced elsewhere or in correlations, including terms hidden from the reader. A general subalgebra interface additionally requires the room corrections of [1, Theorem 1.10] and [1, Theorem 1.11].

On a fixed family, suppose the final density is supported within the initial density: $\operatorname{supp}\rho_1\le\operatorname{supp}\rho_0$. The local displacement identity is then finite and more detailed, even if the reference is singular:
$$
\Delta c=\underbrace{\operatorname{tr}_S[(\rho_1-\rho_0)\log_+\rho_0]}_{W_0}
 +D(\rho_1\Vert\rho_0).
$$
Here $W_0$ is the work read against the **fixed initial slope**, defined in [1, Definition 1.24] and related to displacement by [1, Theorem 3.5]. The total local budget change is $\Delta c$. At finite displacement these are different quantities. Along a path differentiable at a faithful density, $dc=\operatorname{tr}_S(d\rho\log\rho)$, so the instantaneous slope accounts for the first-order change. Replacing that moving slope by the initial slope leaves the nonnegative relative-entropy remainder. If the final state gains mass outside the initial support, the divergence is infinite and this finite slope identity does not apply. The finite decomposition into registered, within-level and turning costs in [1, Theorem 3.5] remains valid. The zero extension of the slope must not be used to replace that infinite displacement by a finite number.

One can test the distinction directly in the three-part example preceding [1, Proposition 4.12]. At the comparison slice part 1 has density $I/2$, so its fixed slope is $-\log2\,I$ and $W_0$ vanishes for every later comparison. Nevertheless $\dot{\langle Z_1\rangle}=k(1/2)/8\ne0$. Part 3 also starts at $I/2$. With $u\ne0$ it has zero first derivative but nonzero second derivative of its $Z_3$ reading. Thus neither absence of motion nor a vanishing second derivative follows from zero fixed-slope work. If change of relations is the question, the receiving contrast after [1, Theorem 2.1] tests it directly. A second derivative with respect to the native parameter needs additional position and clock readings before it represents a physical acceleration.

**Proposition 2.1 (Body, source and reader balance).** Apply the complete account of [1, Proposition 3.9] to a body $A$, source $B$ and reader or represented environment $E$ on the same tensor cut before and after a unitary transaction $W$. Then
$$
\Delta c_A+\Delta c_B+\Delta c_E+
\Delta I(A:B)+\Delta I(AB:E)=0.
$$
If $W=W_{AB}\otimes I_E$, then $\Delta c_E=\Delta I(AB:E)=0$ and $\Delta c_A+\Delta c_B=-\Delta I(A:B)$.

*Proof.* This is [1, Proposition 3.9] on the fixed body–source–reader cut, including its specialisation to an act supported on $AB$. $\square$

This is the common ledger for absorption, emission, a retained record, and a redistribution inside a composite. The names refer to the boundary at which the change is read. A receiver can gain marginal distinction while the source loses it, or can gain access to a correlation without an equal decrease in one named source marginal. Pairwise budgets alone are insufficient when a third family carries part of the relation.

**Balance and inertia.** A persistent body in this language is an organisation whose designated identifying readings remain available through a specified sequence of transactions. It need not be an unchanging collection of material constituents. The identity and retention criteria of Volume V determine which changes preserve that organisation. In particular, [3, Theorem 4.1] separates its correlation components. The sector tests in [3, Theorem 5.1], [3, Theorem 5.2], [3, Theorem 5.3], [3, Theorem 5.4] and [3, Proposition 5.5] ask which components persist. [3, Theorem 8.1] specifies what the recorded history certifies. These distinctions are necessary even when the total correlation cost stays fixed, as in the native partner exchange of [4, Proposition 2.4].

An **inertial interval**, in the limited operational sense used here, is an interval during which the designated boundary records no applied change in the body's cost budget or identifying relation. This definition concerns a boundary account. It is compatible with internal phases and with changes visible at a finer interface. It does not assert a trajectory in an independently given space.

The distinction is mathematically necessary. [1, Proposition 3.6] exhibits internal unitary rotation with constant scalar cost and nonzero density displacement. [1, Proposition 3.7] adds that in dimensions at least three, a constant-cost surface also has directions that change the spectrum. Consequently, neither zero cost derivative nor a fixed scalar amount determines a unique path. The BKM displacement detects changes that the scalar balance alone misses.

Accordingly, a Newtonian persistence law, geodesic law, or inertial mass cannot be obtained merely by renaming cost conservation. A comparison with classical mechanics requires a reproducible position reading, a clock, and a relation between their changes. The relational account already establishes what those readings must preserve and which hidden terms a coarse observer must include.

**Force as a cost derivative.** The least-cost completion of prescribed expectation values gives a natural meaning to a force-like quantity. Let $A_1,\ldots,A_r$ be fixed self-adjoint observables and let $a_i=\operatorname{tr}(\rho A_i)$. On a regular interior patch of their feasible expectation set, [1, Theorem 3.1] gives a least-cost completion $\rho_*(a)$ and a smooth value function
$$
F(a)=c(\rho_*(a)).
$$
After removing scalar redundancies among the observables, its differential is
$$
dF=\sum_i\lambda_i\,da_i,
$$
where $\lambda_i$ are the exponential-family parameters. The pairing of a slope with a change is independent of the coordinates used to record that change.

[1, Proposition 3.2] transports this slope under a change of expectation coordinates by the chain rule.

The proposition explains why different resolutions can report different components of one cost response. It does not prescribe how the recorded expectation values change. A descent equation would additionally need a mobility, a metric used to turn covectors into vectors, and a choice of orientation. The BKM metric is already available as local distinguishability geometry; its existence alone does not choose a gradient dynamics. The intrinsic action is a specified unitary action, whose cost-exchange rule is [1, Theorem 2.1].

In the exchange example below, the same reference cost admits variations of the interior and the shell readings. We shall call the common tendency of the shell states to approach one another *pull*, and their orientation-sensitive response *lean*. The orientation calculation below specifies the reversals and the test. Binding asks whether a specified organisation survives. After the sector tests, [3, Construction 5.6] and [3, Corollary 5.7] illustrate sector transfer and escape. The bounds in [3, Theorem 6.1], [3, Theorem 6.2], [3, Theorem 6.3] and [3, Theorem 6.4] quantify the extent required to change support or form correlations. The far comparison will ask whether a change in correlations can alter the predicted response while every individual description is held fixed.

A simple test separates the conserved reference cost from a proposed energy reading. Take a pure qubit with Bloch vector $(\sqrt3/2,0,1/2)$ and let the $Z$ family act for $\pi/\log3$. The coherence changes sign. The stage cost stays $\log2$, while a proposed energy observable $H=E_0 I+eX$ has mean change $-\sqrt3\,e$. To claim an isolated energy balance one must identify the energy observable and establish its conservation for the relevant acts, or include the exchanges with other factors. To interpret a derivative in newtons also requires calibrating both the cost-to-energy relation and the displacement. The slope calculation alone makes neither assignment.

### 2.2 Common approach and signed transfer

[1, Proposition 4.9] supplies a fully worked encounter for two equal $k$-level factors initially in a pure product $|a\rangle\otimes|b\rangle$. Regard one factor as a source and the other as a body. Their squared overlap $s\in(0,1)$ determines the binary exchange gap $\theta=\log[(1+s)/(1-s)]$. The selected exchange's intrinsic act changes each factor's marginal while preserving the complete account:
$$
\Delta c_A+\Delta c_B=-\Delta I(A:B).
$$
The eigenvalues and orbit are those of [1, Proposition 4.9]. At $t\theta=\pi/2$, correlation is maximal along this orbit; at $t\theta=\pi$, the factors have exchanged their states and the product form is restored. Thus one encounter converts local distinction into correlation and back, using its own state-derived slope.

This illustrates a redistribution, not permanent binding. The exchange expectation remains $s\ge0$, so this same orbit cannot produce the negative-exchange complete fold. The formation and release results compare those different targets explicitly. Nor is the maximum along this one orbit the optimum over all admissible native words.

At $s=0$ the own weights are equal, and at $s=1$ exchange is sharp. Both inputs are stationary. At an intermediate overlap the movement of the two local states gives a second reading of the same act. To separate a common response from a signed response we now retain a binary shell on each side as in Theorem 1.1.

**Theorem 2.2 (Common approach and signed transfer).** On the two shells $A,B$ use Pauli readings $X,Y,Z$, with $[Y,X]=-2iZ$. Prepare
$$
 \sigma_A=(I+aY)/2,\qquad \sigma_B=(I+xX+bY)/2,\qquad
 |a|\le1,\quad x>0,\quad x^2+b^2\le1.
$$
Let the full input, in the order of Theorem 1.1, be $\Gamma\otimes(\sigma_A\otimes\sigma_B)$. The signed means are $a,b$. The $X$ mark $x$ provides a reference on the second shell. Let $r=\operatorname{Tr}(\Gamma V)$. Then
$$
 z=\frac{1+ab}{2},\qquad s=rz,\qquad
 \phi=t\Delta(s),\qquad L=\sin^2(\phi/2).
$$
The means of the three tests on the second shell satisfy
$$
 X_B(t)=x(1-L),\qquad Y_B(t)=b+(a-b)L,\qquad
 Z_B(t)=\tfrac12 rxa\sin\phi .
$$
The vector sum of the means on both shells stays $(x,a+b,0)$. Write $D(t)$ for twice the trace distance between the two shell marginals. Then
$$
 \begin{aligned}
 D^2(0)&=x^2+(a-b)^2,\\
 D^2(t)&=D^2(0)\cos^2\phi+r^2x^2a^2\sin^2\phi\le D^2(0).
 \end{aligned}
$$

*Proof.* The expectation of the shell exchange is $\operatorname{Tr}(\sigma_A\sigma_B)=(1+ab)/2$. Thus the signed product comes from the overlap. Since $x>0$, $|b|<1$ and hence $|s|<1$. Tracing out shell $A$ in Theorem 1.1 gives
$$
 (\sigma_t)_B=u^2\sigma_B+w^2\sigma_A+i r u w[\sigma_A,\sigma_B].
$$
Use the displayed Pauli commutator. Every matched additive reading $Q_A+Q_B$ commutes with the full exchange. Subtracting the two vectors now gives components $x\cos\phi,(b-a)\cos\phi,rxa\sin\phi$ in the order $B-A$. The eigenvalues of the difference of two binary densities are plus and minus half the length of this vector. Squaring and using $|ra|\le1$ proves the claim. $\square$

For $a=b=0$ the distance is $x|\cos\phi|$. If $r\ne0$ the shells first coincide at $|\phi|=\pi/2$ and then separate again. More generally the distance decreases to its first minimum on that interval whenever the curve is nonconstant. This is the precise sense of approach used here. Unitarity permits the return. The contraction concerns the two marginals of one prepared pair and gives no monotone law for all histories.

For $a=\pm2/3$ and $b=1/2$, the very same $Y_B$ test moves above or below its initial value for $L>0$. The change on $A$ exactly compensates it. The three means refer to separate trials with common preparation. Their consistency can be tested without observing the phase, since
$$
 Z_B(t)^2=(rxa)^2L(1-L),\qquad L=1-X_B(t)/x .
$$
This last equation uses the contrast term of Theorem 1.1 as well as the rate. Fitting an independent angle to the $X$ record alone would lose that test.

The neutral case also allows a reading that forgets the orientation of the mark altogether. Theorem 3.1 follows its magnitude in arbitrary finite dimension. This leads to a distinction between the rate at which the mark moves and the sensitivity of the local cost to that motion.

**Crossing the boundary.** The directed notion of *far* in [1, Definition 1.15] is algebraic: $\operatorname{Att}(A\mid B)=B_A$, where $B_A=\operatorname{alg}(I,\rho_A)$ is the spectral-value algebra. Far reading retains the spectral-value alternatives without resolving finer source directions. It can still carry classical spectral correlations. The condition is directed and contains no spatial distance. In particular, it also holds for a product pair, which supplies no correlated source information.

The pure product in [1, Proposition 4.9] is already far in both directions before the exchange. It can change because the chosen family crosses the cut. In Theorem 2.2 a nonzero $r$ can change a neutral shell while every one-constituent reading in the cores is blank. Theorem 4.3 constructs such cores. Whether the separate inventories suffice depends on the core pairs allowed by the preparation. The algebraic far condition need not make those inventories sufficient.

For a body $A$, a source $B$, and a reader $E$, Proposition 2.1 gives the full account. These roles are relative to the comparison: the reader can be a constituent of a larger system, and no observer outside that larger system is assumed. The reader may see a change in $A$ while failing to retain $I(A:B)$ or $I(AB:E)$. A force attribution based on the visible marginal must then be checked against the omitted correlation terms. The structured-interface identities extend this comparison to a boundary that combines classical sectors and matrix blocks. An apparent mismatch at one resolution can thus be a correctly quantified mismatch of retained information. The full correlation term is a quantity of the specified state and cut; a coarse reader cannot infer its value uniquely unless its actual records identify it.

None of these accounts requires an intermediate material object moving through a preassigned space. A transaction relates states and boundary records. Conversely, omitting a spatial representation from the algebra does not prove instantaneous transmission between physical laboratories. A propagation claim requires an operational arrangement of sender, receiver, clocks, and permitted transactions. The finite histories of [2, Definition 2.1], [2, Proposition 2.2] and [2, Proposition 1.3] supply the language in which that claim can be tested.

There are consequently three operations to keep distinct. [1, Definition 1.15] restricts the form in which joint correlations are available. An inventory may then discard their joint probabilities altogether. Finally a rule may replace the interior by a fresh one during an encounter. Construction 4.4 quantifies the second loss for a pair already far in both directions. Proposition 1.3 quantifies the change caused by the third operation even without an intermediate measurement.

### 2.3 Radial cost and the comparison of slopes

A simple state-space calculation illustrates what a common cost law does determine. On $M_n(\mathbb C)$, choose a rank-one projection $P$ and consider
$$
\rho_n(t)=(1-t)I/n+tP,\qquad 0\le t<1.
$$
The parameter measures departure from the own blank along this particular radial line. It is not an elapsed time or a distance.

**Proposition 2.3 (Radial cost response).** For $n\ge2$ and $0<t<1$,
$$
F_n(t):=\frac{d}{dt}c(\rho_n(t))
=\frac{n-1}{n}\log\frac{1+(n-1)t}{1-t}>0.
$$
For fixed $n$, as $t\downarrow0$,
$$
c(\rho_n(t))=\frac{n-1}{2}t^2
-\frac{(n-1)(n-2)}6t^3+O(t^4),
$$
and
$$
\frac{F_n(t)}{c(\rho_n(t))}
=\frac2t\left(1-\frac{n-2}{6}t+O(t^2)\right).
$$

*Proof.* The eigenvalues are $a=(1+(n-1)t)/n$ once and $b=(1-t)/n$ with multiplicity $n-1$. Differentiate $\log n+a\log a+(n-1)b\log b$; the constant derivative terms cancel because $a'+(n-1)b'=0$. The logarithm ratio is positive. Taylor expansion of the two logarithms gives the displayed series, and division gives the last formula. The expansion is at fixed $n$; it is not uniform when $nt$ is unrestricted. $\square$

The leading response-to-cost ratio is independent of capacity on this family of paths. This is a useful common feature of near-blank cost geometry. To interpret it as a gravitational universality statement one would still have to show why the observed displacement follows these paths, how cost corresponds to the body's source and response readings, and how a measured spatial field is obtained. No such identification follows from the Taylor coefficient alone.

**Comparing two slopes.** Faithful densities permit another exact comparison useful when a boundary's retained description changes. Let $\rho$ and $\sigma$ be faithful densities on the same algebra, with modular actions $\alpha_t^\rho(A)=\rho^{it}A\rho^{-it}$. Define
$$
u_t=\sigma^{it}\rho^{-it}.
$$

**Proposition 2.4 (Finite slope cocycle).** The unitaries $u_t$ satisfy
$$
u_{t+s}=u_t\alpha_t^\rho(u_s),\qquad
\alpha_t^\sigma(A)=u_t\alpha_t^\rho(A)u_t^*,\qquad
\dot u_0=i(\log\sigma-\log\rho).
$$

*Proof.* Substitute the definition and use the group laws for powers of each fixed density. The middle identity follows by cancelling adjacent $\rho^{\pm it}$. Differentiation at zero gives the last identity. No commutation between $\rho$ and $\sigma$ is required. $\square$

The cocycle compares two local descriptions of intrinsic action. Its derivative is an operator difference of cost slopes. Converting it into a proper acceleration requires a worldline and clock comparison that are not contained in this algebraic identity. The distinction is particularly relevant to gravity: a common informational account of changes of reading is available before a spacetime interpretation, while a gravitational field equation remains an additional result to establish.

In Theorem 2.2 the three means belong to one shell under one exchange. Their common dependence on $s$ is fixed by that matching. Receiving tests on two different systems need not inherit the same gain. In Chapter 5, Theorem 5.1 specifies how each receiver couples to the common source and shows how the two gains enter the joint law.

### 2.4 Conjugation and exchange symmetries

The preservation account of [1, Theorem 1.23] supplies both the scalar correlation cost $C_\pi$ and the correlation operator $R_\pi$ on a specified constituent cut. The latter has expectation $C_\pi$ and is its gradient on the faithful domain. A transaction redistributes marginal and correlation terms within that same account; [1, Proposition 4.9] gives an explicit native example.

To pass from that account to composite matter, we need to distinguish components of a response from independently postulated interactions. A symmetry decomposition can separate how the same $K_S$ or $R_\pi$ changes under conjugation and exchange. It cannot create another cost or require a nonzero interaction in every component.

**Proposition 2.5 (Symmetry components).** Fix entrywise conjugation $J$ in specified bases, and a swap $V$ between two equal factors. On the real space of Hermitian operators let
$$
\mathcal J(A)=\overline A,\qquad
\mathcal E(A)=VAV^*,\qquad
P_{\epsilon\eta}=\tfrac14(\mathrm{id}+\epsilon\mathcal J)(\mathrm{id}+\eta\mathcal E),
\quad\epsilon,\eta\in\{+1,-1\}.
$$
If $J$ and $V$ commute, these are four mutually orthogonal projections for the Hilbert–Schmidt form. They are also orthogonal for the BKM metric at the blank. At another faithful state this conclusion holds if the state is invariant under both operations. For two binary factors the four real dimensions are $7,3,3,3$, in the order $(++),\ (+-),\ (-+),\ (--)$.

*Proof.* The two commuting orthogonal involutions admit simultaneous eigenspaces, and the displayed polynomials are their spectral projections. At the blank, the full BKM form is a scalar multiple of Hilbert–Schmidt. At an invariant state, covariance of the logarithmic derivative makes both operations isometries of that form. For the dimension count, use the sixteen Hermitian Pauli tensors: conjugation changes the sign of each $Y$, and exchange interchanges the tensor positions. The symmetric and antisymmetric combinations give the stated counts. $\square$

Apply these projections to a tangent, to a slope, or to $R_\pi$ after specifying its cut. One can group the two exchange-odd sectors together and obtain three response classes. Such grouping is a bookkeeping choice. In particular, the exchange-odd tangent is not $C_\pi$, and a fold projector is itself exchange-even under swap conjugation $\mathcal E$. Its antisymmetry is the action of exchange on its supporting vector. Confusing these two actions would make an antisymmetric interior disappear from the proposed classification.

For a specified slope, $P_{++}K$ and $P_{-+}K$ separate its common and signed exchange-even components. The remaining projections describe exchange-odd components. The correlation operator $R_\pi$ contributes wherever it has a component. The classification of readings by the readable cost asks a related but different question. Which responses of an actual receiver persist or reverse under a change of orientation? Even a real exchange with $P_{-+}K=0$ can transfer a nonzero signed reading. The distinction matters whenever one tries to count interactions by counting projections.

Conjugation-even scalar cost, conjugation-odd signed readings, and exchange-sensitive correlation responses thus coexist in one algebraic account. A signed observable $Q$ with $\overline Q=-Q$ has a sign-reversed expectation in the conjugate configuration. The product $Q_A\otimes Q_B$ is conjugation-even, so it can contribute to a symmetric comparison between two signed boundaries. More explicitly, if an analytic interaction contribution $F(q_A,q_B)$ vanishes on both axes and satisfies $F(-q_A,-q_B)=F(q_A,q_B)$, its first possible nonzero Taylor term is $gq_Aq_B$. The coefficient can vanish and its sign is unrestricted; higher allowed terms can be leading. A vanishing total signed reading also gives no spatial screening theorem without a spatial encounter and its response.

The exchange of Theorem 2.2 supplies an example in which both variations of the same family cost can be calculated. With the matching fixed,
$$
 dc=\frac{\Delta(s)}4\big[(1+ab)\,dr+r(b\,da+a\,db)\big].
$$
Indeed $dc=c'(s)\,ds$ by Theorem 1.1. The first term allows a change of the interior with both shell inputs unchanged. The second allows an orientation change at fixed interior. A sign reversal is a finite comparison, so its effect must be computed from the full law. Even in this example the product $ab$ enters the exchange weight before the logarithm. Adding two independently fitted frequencies would change the answer.

### 2.5 Curvature, signed cost and a neutral forecast

The geometry of cost gives useful exact differences between local capacities. Proposition 2.3 computes the rank-one radial cost response and its leading derivative-to-cost ratio $2/t$, together with its capacity-dependent correction. These are properties of that chosen state-space path. Calling its parameter a distance or its derivative a physical force would add a calibration and a dynamical identification absent from the calculation.

**Proposition 2.6 (Two curvature comparisons).** Let $n\ge2$ and $T=|0\rangle\langle0|-I/n$. At the blank, the Bogoliubov–Kubo–Mori (BKM) and symmetric logarithmic derivative (SLD) squared norms both equal $n-1$. Over all faithful densities on $M_n$,
$$
\min_{\rho>0,\ \operatorname{Tr}\rho=1}g_{\mathrm{BKM},\rho}(T,T)
=\min_{\rho>0,\ \operatorname{Tr}\rho=1}g_{\mathrm{SLD},\rho}(T,T)
=\bigl(\operatorname{Tr}|T|\bigr)^2
=\frac{4(n-1)^2}{n^2}.
$$
Both minima are attained at $\rho_*=|T|/\operatorname{Tr}|T|$. For $n=2$ this is the blank, with value $1$. For $n=3$ it is $\operatorname{diag}(1/2,1/4,1/4)$, with value $16/9$, below the blank value $2$.

*Proof.* For a faithful $\rho$, define the Hermitian $L$ by $T=(\rho L+L\rho)/2$. Then $g_{\mathrm{SLD},\rho}(T,T)=\operatorname{Tr}(\rho L^2)$ as in [2, §1.6]. In an eigenbasis of $\rho$ with eigenvalues $p_i$, compare the coefficients of $|T_{ij}|^2$ in the two squared norms. The BKM Hessian in [1, Proposition 1.6] and the SLD equation give, respectively,
$$
 \int_0^1\frac{du}{(1-u)p_i+up_j}\ \ge\ \frac{2}{p_i+p_j}.
$$
Convexity of the reciprocal gives the inequality, strict when $p_i\ne p_j$. This proves the comparison in [2, §2.4] and gives equality of the norms exactly when $[\rho,T]=0$. At the blank both coefficients are $n$, so the common value is $n\operatorname{Tr}(T^2)=n-1$.

Put $S=\operatorname{sign}T$. Since $T$ is invertible, $S^2=I$. The SLD equation and weighted Cauchy–Schwarz give
$$
\operatorname{Tr}|T|
=\operatorname{Re}\operatorname{Tr}(\rho SL)
\le\sqrt{\operatorname{Tr}(\rho S^2)\operatorname{Tr}(\rho L^2)}
=\sqrt{g_{\mathrm{SLD},\rho}(T,T)}.
$$
The coefficient inequality gives the same lower bound for the BKM norm. At the faithful density $\rho_*$, state and tangent commute, so both squared norms are $\sum_i T_{ii}^2/(\rho_*)_{ii}=(\operatorname{Tr}|T|)^2$. Finally, $\operatorname{Tr}|T|=2(n-1)/n$. $\square$

The common minimum leaves the operational roles of the two metrics distinct. This tangent is conjugation-even in the displayed basis, so its minimum cannot establish a nonzero odd charge. Similarly, additive BKM curvature along a product path of $2m$ identical binary displacements is $2m$ times the one-factor value. This is an exact relation between response curvatures. A claim that it equals an inertial mass ratio requires a common displacement variable, an operational clock, and the mechanical conversion established for that system.

An orientation can also carry geometry before it carries a physical magnetic moment. For the normalised binary vector
$\cos(\theta/2)|0\rangle+e^{i\phi}\sin(\theta/2)|1\rangle$, the connection $i\langle\psi|d\psi\rangle$ has curvature $-\tfrac12\sin\theta\,d\theta\wedge d\phi$ and flux $-2\pi$. This computes the line-bundle orientation of a pure-state family. It does not supply a coupling to an electromagnetic field.

**What a test can resolve.** The common protocol construction in [2, Theorem 1.14] supplies the geometry used here. A fixed receiving test family determines which changes of the composite it distinguishes, the Fisher metric of its prediction law, and the least BKM cost of an input variation producing a specified change in that law. To read the actual first-order work, its real effect span must also contain the actual logarithmic slope. A metric on tested directions alone cannot guarantee that requirement.

For a composite, the task is therefore to identify its source, encounter and receiving effects, then apply the same protocol result. In particular, symmetry components invisible to those effects cannot be inferred from the visible components. This preserves one cost geometry across local, shell and bulk applications while allowing different boundaries to retain different information.

**Reversing the orientation.** In the fixed bases of Theorem 2.2 the mark $X$ is real and $Y$ is imaginary. Conjugation reverses the prepared $Y$ means. Simultaneously reversing both can also be implemented by $X$ on each shell, which preserves the exchange. Keep the test axes and the forward extent fixed. Both $X_B(t)$ and $D(t)$ are unchanged under this joint reversal, whereas $Y_B(t)$ and $Z_B(t)$ reverse. This comparison changes preparations. Transport of the entire description, including tests and the time orientation of an antiunitary map, is the different operation in [1, Proposition 1.29].

**Proposition 2.7 (A signed cost change and a neutral forecast).** In Theorem 2.2 take $b=1/2$, $x=1/4$ and $a=\pm2/3$. For sufficiently small positive extent and $0<r\le1$ the second shell gains reference cost for the positive preparation and loses it for the negative one. The two shells approach one another in both preparations.

More generally keep the same cores and matching in three trials. Compare the prepared signs $(a,b)$, $(-a,b)$ and $(0,b)$ with $|ab|\le1/3$ and $r\ge0$. Let the positive or zero gaps recovered from the $X$ marks be $\Delta_+,\Delta_-,\Delta_0$ respectively and put $s_\pm=\tanh(\Delta_\pm/2)$. Then
$$
 s_++s_-=r,\qquad s_+-s_-=rab,\qquad
 \boxed{\Delta_0=2\operatorname{atanh}\!\left(\frac{s_++s_-}{2}\right).}
$$

*Proof.* Put $R_B^2=X_B^2+Y_B^2+Z_B^2$. The two eigenvalues of the local density are $(1\pm R_B)/2$, so the local reference cost is the increasing function $c(R_B)$ of Theorem 1.1 on $[0,1]$. Using Theorem 2.2 gives the exact change
$$
\begin{aligned}
 R_B^2(t)-R_B^2(0)
 &=\big[2b(a-b)-2x^2+(rxa)^2\big]L\\
 &\quad+\big[x^2+(a-b)^2-(rxa)^2\big]L^2 .
\end{aligned}
$$
The coefficient of $L$ is $1/24+r^2/36$ or $-31/24+r^2/36$. Since $L>0$ tends to zero as $t$ decreases to zero in both cases, the signs follow. The distance formula has a strict initial decrease in both cases. The full cost account includes the shells, cores and their correlations, as in Proposition 2.1.

For the three trials use $s_\pm=r(1\pm ab)/2$ and $s_0=r/2$. The stated range gives $0\le\Delta\le\log5<\pi$. At extent one the measured mean determines $\Delta=2\arccos\sqrt{X_B(1)/x}$ on this branch. Addition and subtraction give the two identities and inversion gives the forecast. $\square$

At $r=3/4$ and $ab=1/3$ the first two gaps are $\log3$ and $\log(5/3)$. They predict $\log(11/5)$ in the neutral trial. One can therefore hold out the entire third mark curve, including its first minimum. If $r$ is known separately, the first two trials also test the matching. At $r=0$ the mark cannot distinguish signed products. Beyond the prescribed branch a mark can recur and the inversion needs additional records to distinguish the possible branches.

The common approach and the signed cost change use the same $L$. Neither is an additional term in the generator. The sign test concerns the local entropy deficit. The approach test concerns the distinguishability of the pair. The first can reverse while the second continues in the same direction.

The matched sum $Y_A+Y_B$ in Theorem 2.2 illustrates the difference between conservation and transfer. A comparison of the sum alone gives the same answer for all extents. An individual shell can nevertheless register a change with either sign. Holding only the sum also misses the contrast term in the $Z$ record. A reading can be conserved at one resolution while its redistribution carries the message at another.

![Both distances decrease over the first unit of extent. The second shell gains cost for positive orientation and loses it for negative orientation.](figures/approach.png)

*Figure VIII.1. For $b=1/2$, $x=1/4$ and $r=3/4$, both pairs approach over $0<t\le1$. Their initial distances and rates differ. The right panel subtracts the initial cost of shell $B$ in each trial. Its sign distinguishes the orientations in Proposition 2.7.*

The oriented $Y$ test is odd under the specified conjugation and its matched sum is conserved. This supplies both tests for a signed label in [4, Proposition 3.5]. Enlarging the encounter class would require checking conservation again.

## 3. Scalar response and its inverse

The scalar question reverses the order of inference. Impose a common displacement, measure the change in cost, then ask which organisations could give that entire response curve.

### 3.1 Scalar motion under exchange

The signed readings of Proposition 2.7 change when we reverse an orientation. What can a reader see who retains only the amount of local distinction? We can answer this without adding a generator. In the neutral experiment of Theorem 2.2 the local states move on a single line. The same experiment works in any common shell dimension. This gives an actual oscillation, a local cost and a test of how strongly the cost responds to a common displacement.

Take $d\ge2$, write $\tau(A)=\operatorname{Tr}(A)/d$ and choose a nonzero Hermitian $X$ with $\tau(X)=0$. In this section $X$ can be any such matrix. Use the line
$$
 \rho_X(\theta)=\frac{I+\theta X}{d},\qquad
 C_X(\theta)=\tau\big((I+\theta X)\log(I+\theta X)\big).
$$
The second expression is exactly the reference cost of the first. We use a faithful interval containing $0$ and a positive endpoint $x$. The coordinate is calibrated by the specified initial mark, so rescaling $X$ while keeping the same name for $\theta$ would change the comparison.

**Theorem 3.1 (A common scalar motion).** In Theorem 1.1 prepare the two shells in $\rho_X(0)\otimes\rho_X(x)$ independently of the interior pair. Let $\Theta=x/2$ and $\nu=|\Delta(r/d)|$. The two marginal states are $\rho_X(\theta_A)$ and $\rho_X(\theta_B)$, where
$$
 \theta_A(t)=\Theta(1-\cos\nu t),\qquad
 \theta_B(t)=\Theta(1+\cos\nu t).
$$
Thus $h=\theta_B-\Theta$ obeys $h''+\nu^2h=0$. If $r\ne0$ the derivative of the second local cost at the first meeting determines its coupling $G_X=C_X'$ at the offset,
$$
 \left.\frac{d}{dt}C_X(\theta_B(t))\right|_{t=\pi/(2\nu)}
     =-\nu\Theta G_X(\Theta).
$$
For a fixed $d,r,x$ the motion of the coordinate is common to all the admitted $X$. The scalar cost curves are invariant under changes of basis of $X$.

*Proof.* The blank on the first shell fixes the shell exchange mean to $z=1/d$. The product preparation makes the cross term in the second marginal proportional to $[\rho_X(0),\rho_X(x)]=0$. The second marginal is the original marked density with weight $\cos^2(t\Delta(r/d)/2)$ and the blank with complementary weight. Interchanging the weights gives the first. Affinity along the line gives the two coordinates. Differentiation proves the slope identity and spectral invariance gives the last assertion. $\square$

For known $X$ the mark can be read as $\operatorname{Tr}(\rho_X(\theta)X)/\tau(X^2)=\theta$. Even with no oriented test, the spectrum gives $C_X$ and hence $\theta$ on the specified positive half-line by strict increase below. A single outcome does not supply a spectrum. The sinusoid concerns the coordinate. The cost generally contains further harmonics. At $r=0$ the exchange is silent although the cost curve as a function of preparation still exists. At $r\ne0$ the local oscillation coexists with constant cost of the complete stage and constant weights of the acting family. The balance is exactly [1, Theorem 1.23].

### 3.2 Strength and error of the quadratic approximation

Consider several types $X$ at the same offset. Is their response to a small common change of that offset proportional to the amount already held? The answer depends on the range of displacement and on what is counted. In particular an unchanged pure core in [4, Construction 3.4] contributes a constant to the composite cost and zero to this derivative.

**Theorem 3.2 (Scalar coupling and its error).** Write $m_j=\tau(X^j)$ and $\epsilon=\theta\|X\|_{\mathrm{op}}$. On the faithful interval
$$
 G_X(\theta)=\tau\big(X\log(I+\theta X)\big),\qquad
 C_X''(\theta)=\tau\big(X^2(I+\theta X)^{-1}\big)>0.
$$
For $\theta>0$ with $\epsilon<1$,
$$
 \boxed{\left|\frac{\theta G_X(\theta)}{2C_X(\theta)}-1\right|
 \le \frac{\epsilon(1+\epsilon)}{6(1-\epsilon)^2}.}
$$
The first corrections are
$$
 \theta G_X-2C_X=-\frac{m_3}{6}\theta^3+
                         \frac{m_4}{6}\theta^4+O(\theta^5).
$$

*Proof.* Diagonalise $X$. The constant term of the first derivative sums to zero by tracelessness. Differentiate once more to obtain the positive sum displayed above. Since $C_X(0)=G_X(0)=0$, integration twice gives
$$
 2C_X(\theta)=2\theta^2\int_0^1(1-v)C_X''(v\theta)\,dv
 \ \ge\ \frac{\theta^2m_2}{1+\epsilon}.
$$
Subtract this integral from $\theta G_X$ and integrate the factor $2v-1$ by parts. The boundary term vanishes, leaving the third derivative
$$
 \theta G_X-2C_X=\theta^3\int_0^1v(1-v)C_X^{(3)}(v\theta)\,dv .
$$
Each eigenvalue $\lambda$ contributes $-\lambda^3/(1+v\theta\lambda)^2$ to the normalised sum for the third derivative. Its absolute average is at most $m_2\|X\|_{\mathrm{op}}/(1-\epsilon)^2$. The integral of $v(1-v)$ is $1/6$. This proves the bound. The convergent series
$$
 C_X(\theta)=\sum_{j\ge2}\frac{(-1)^j m_j}{j(j-1)}\theta^j
$$
gives the correction after termwise differentiation. $\square$

At a common small $\Theta$ the proportionality factor is approximately $2/\Theta$. This compares different types at one setting. Varying the setting of a single type instead gives $G_X/\sqrt{C_X}\to\sqrt{2m_2}$ as $\theta\downarrow0$. The distinction matters even for two binary shells. Also, under a common reparametrisation $\theta=f(y)$ the derivative acquires the common factor $f'(y)$. Independent changes of units for each type would destroy the content of the test.

### 3.3 Where the deviation changes sign

The displacement from the blank towards a pure state in Proposition 2.6 gives a useful exact test. Set $k=d-1$ and $X=d|0\rangle\langle0|-I$, so its eigenvalues are $k,-1,\ldots,-1$. Here the stiffness $m_2=k$ grows with dimension. It does not fix the sign of the correction at all offsets.

**Proposition 3.3 (Exact change of sign).** Put $D(\theta)=\theta G_X(\theta)-2C_X(\theta)$ on $0<\theta<1$. For $d=2$ it is positive throughout. For $d>2$ it is negative up to $\theta_*=(d-2)/(d-1)$, zero there and positive above it.

*Proof.* Write $a=1+k\theta$, $b=1-\theta$. Directly from Theorem 3.2,
$$
 C_X=\frac{a\log a+kb\log b}{d},\quad
 G_X=\frac{k}{d}\log(a/b),\quad C_X''=\frac{k}{ab}.
$$
We have $D(0)=D'(0)=0$ and
$$
 D''(\theta)=\theta C_X^{(3)}(\theta)
 =\frac{\theta k\,[2k\theta-(k-1)]}{a^2b^2}.
$$
For $k=1$ this is positive. Otherwise the derivative $D'$ first decreases strictly and then increases strictly. There can be at most one positive zero of $D$ since it starts by decreasing and can turn up only once. At $\theta_*=(k-1)/k$ the two arguments are $k$ and $1/k$, giving $D=0$ exactly. This also proves both strict signs. $\square$

A ternary shell therefore crosses at $1/2$. At fixed dimension the sign can even be changed near zero by replacing $X$ by $-X$ when $m_3\ne0$. All these examples have positive stiffness. The size of the tangent cost and the direction of the first departure are separate data.

![Two shell amplitudes meet and return. The ternary cost response changes sign relative to the quadratic prediction at one half.](figures/scalar.png)

*Figure VIII.2. Left, the two normalised coordinates of Theorem 3.1 during one cycle. Right, the fractional error $\theta G_X/(2C_X)-1$ of the quadratic comparison for the binary and ternary directions of Proposition 3.3. The value at zero is the continuous limit. The horizontal variable on the right is a preparation, not elapsed extent.*

**The Higgs comparison.** The relational question behind the Higgs comparison is whether a single scalar change can couple more strongly to organisations which hold more local distinction. Theorem 3.1 produces the changing scalar and a nonzero frequency in a specified encounter. Theorem 3.2 derives the leading coupling from the information cost of the responding part. Proposition 3.3 determines where the approximation changes direction. Construction 3.4 will give a family with exact proportionality across different protected labels at finite offset.

The common displacement is a feature of the preparation and the matched action. One may hold the cost profile fixed and turn off the oscillation by changing $r$. One may also keep the oscillation and change the cost profile. Thus the curvature at a minimum cannot by itself supply a moving scalar. The comparison uses a variable amount of local organisation. It requires no mass substance, and the name of the comparison adds no equation to the construction.

### 3.4 What can a scalar response identify?

The classification in [4, Theorem 4.4] describes the sectors preserved by an encounter family. Theorem 3.1 follows a scalar motion without changing that family of labels when measured on a separate probe. Can a single probe both see a conserved amount and distinguish the organisations carrying it? To avoid assigning a response coefficient to each type, give every counted unit the same binary mark.

**Construction 3.4 (A shared reader for different sectors).** Set $D=\sum_j(d_j+1)$ for the capacities in [4, Theorem 4.4]. Give a probe $D$ equally likely addresses $(j,l)$ with $1\le l\le d_j+1$, each carrying a binary cell. Mark the cell by $(I+xZ)/2$ when $l\le R_j$, leaving it blank otherwise, with $0<x<1$. Keep the load label fixed in a trial. Match this probe to a blank first shell. Both shells have algebra $M_{2D}(\mathbb C)$. Use the same independent interior preparation in every trial. For $N(R)=\sum_j R_j$ the cost and slope at displacement $\theta$ are
$$
 \begin{gathered}
 C_R(\theta)=\frac{N(R)}D\,f(\theta),\qquad
 G_R(\theta)=\frac{N(R)}D\,\operatorname{atanh}\theta,\\
 f(\theta)=\tfrac12\big[(1+\theta)\log(1+\theta)
                     +(1-\theta)\log(1-\theta)\big].
 \end{gathered}
$$
At each $0<\theta<1$ the slope is proportional to the responding cost across the whole list, with factor $f'(\theta)/f(\theta)$. At $\theta=0$ both readings vanish and the factor is undefined. The identity $fG_R=f'C_R$ holds throughout the faithful interval.

*Verification.* The displacement matrix $X_R$ is a direct sum of $N(R)$ copies of $Z$ and $D-N(R)$ zero blocks. Each marked block contributes $f(\theta)/D$ to the cost and $f'(\theta)/D$ to its derivative. For $N(R)>0$, Theorem 3.1 gives the common frequency $\nu=|\Delta(r/(2D))|$, with oscillation when $r\ne0$. For $N(R)=0$ we have $X_R=0$. Both shells stay blank by Theorem 1.1, so their readings reveal no frequency even when the exchange gap is nonzero.

The cost is computed on the probe. It need not equal the cost of the source. For an explicit preparation let $P_R$ be the stable block projections. With fresh probe resources choose a purification $\psi_R$ of each displayed probe state. The map
$$
 \xi\ \longmapsto\ \sum_R P_R\xi\otimes\psi_R
$$
is an isometry by orthogonality and completeness. With orthogonal ready and output flags [2, Proposition 4.3] implements it while retaining the purification factors. On a definite block the state of the source is unchanged and independent of the probe. Coherences between different blocks need not survive restriction. $\square$

The reader uses the same binary alternative at every active address. In a three-output conversion the occupied source accounts for three units. After emission each outgoing group accounts for one. Each unit contributes the same increment $f(\theta)/D$ at the original capacity. At a known positive displacement the conditional $Z$ mean at $(j,l)$ is $\theta$ for $l\le R_j$ and zero otherwise. Counting the nonzero means in group $j$ recovers $R_j$. The scalar cost of the **whole probe** retains only $N(R)$. Tracing out the address before computing cost gives $f(N(R)\theta/D)$, generally a different number. This distinction is the cost version of the inventory question of Construction 4.4.

Compare the equal and opposite units of [4, Theorem 4.3] and the neutral unit of the three-group model with the same probe capacity, mark and interior preparation. Their scalar reports agree at every extent. The signed test separates them. The source, the four emitted position words of [4, Construction 5.3] and their coherent superpositions all have the same full load vector. Even the resolved reader cannot decide whether the two signed groups are bound. The phase test of [4, Construction 5.3] can. In the two-menu example following [4, Theorem 4.4] the last load is no longer conserved, so using it as a persistent input would be an error.

**Theorem 3.5 (Information in a scalar response curve).** For fixed capacity $d$, the coefficients through order $d$ of $C_X$ at zero determine the spectrum of $X$, with multiplicities. In Theorem 3.1 a known nonzero frequency and a calibrated mark allow the same recovery from the exact trajectory over the first half-cycle. They do not recover a choice of eigenvectors.

More generally let $\mu_X$ assign each eigenvalue its multiplicity divided by the capacity. For two nonzero directions, possibly of different capacities, the ratios $G_X/C_X$ and $G_Y/C_Y$ agree on an open interval of common positive faithful displacements exactly when the restrictions of $\mu_X,\mu_Y$ to nonzero eigenvalues are proportional.

*Proof.* The series in Theorem 3.2 recovers $m_2,\ldots,m_d$. Together with $m_1=0$, multiplying by $d$ gives the power sums $p_j$. For clarity, expanding the logarithmic derivative of $\prod_i(1+\lambda_i u)$ gives the recursion
$$
 e_0=1,\qquad j e_j=\sum_{i=1}^j(-1)^{i-1} e_{j-i}p_i .
$$
These are the elementary symmetric coefficients of the characteristic polynomial, so they determine the multiset. The first half-cycle covers the whole preparation interval and a change of eigenbasis leaves every cost unchanged.

For the second claim, equality of logarithmic derivatives implies $C_X=cC_Y$ there for some $c>0$. Real analyticity extends the equality to the connected common faithful interval containing zero. The series gives equality of the moments of orders $j\ge2$ up to this same factor. On the finite union of the nonzero spectra the signed measure $\lambda^2(\mu_X-c\mu_Y)$ therefore integrates every polynomial to zero. Interpolate a polynomial equal to one on any selected value and zero on all others. Each weight vanishes, proving proportionality. Conversely zero eigenvalues of the displacement contribute nothing to either cost or derivative. Proportionality on the other values proves the ratio identity. $\square$

Construction 3.4 varies the weight of the zero directions. In Proposition 3.3 the ternary ratio equals $2/\theta$ at just one positive displacement. Theorem 3.5 requires an exact curve. Estimating high derivatives from noisy records is a separate problem.

In the Higgs comparison a neutral unit can respond to the scalar probe, while equal scalar responses can mask opposite signs. Chapter 6 uses the shared clock to isolate the local slope.

## 4. What the separate inventories miss

The total correlation missing from separate inventories can be calculated exactly. Does adding that number restore prediction? We hold it fixed while changing how the interior patterns are paired.

### 4.1 Hidden correlations and the size of a type class

For a specified tensor cut $\pi=(S_1,\ldots,S_m)$, [1, Theorem 1.23] gives
$$
c_S=\sum_i c_{S_i}+C_\pi,
\qquad
C_\pi=D(\rho_S\|\bigotimes_i\rho_{S_i})\ge0.
$$
The marginal census and the whole-state account differ by exactly the correlation cost at the specified cut. This is not an additional constituent density. Its value is identified only when it is constant across the configurations compatible with the records, as [2, Theorem 1.2] requires. The states
$$
\beta_2\otimes\beta_2,
\quad \tfrac12(|00\rangle\langle00|+|11\rangle\langle11|),
\quad |\Phi^+\rangle\langle\Phi^+|
$$
have identical cell marginals and whole costs $0,\log2,2\log2$, respectively. Every single-cell census is identical, while joint tests distinguish them. The first two also demonstrate that hidden relational cost need not be quantum entanglement.

<!-- keep 6 lines -->

**Theorem 4.1 (Receiver-inclusive census audit).** Let a unitary act on a genuine tensor product $S\otimes E$, with $S$ carrying a fixed cut $\pi$. Between its initial and final states,
$$
-\Delta\sum_i c_{S_i}-\Delta C_\pi
=\Delta c_E+\Delta I(S:E).
\tag{4.1}
$$
If only interfaces of these factors are read, each local cost is replaced by its interface cost plus its room discrepancy and retention as in [1, Proposition 3.10].

*Proof.* Apply [1, Theorem 1.23] to the cut $(S,E)$, then refine $S$ by $\pi$ using [1, Proposition 3.8]. This is the nested preservation account illustrated by [1, Proposition 3.9], now with an arbitrary source cut. Taking its endpoint difference gives (4.1). [1, Theorem 1.10] supplies the interface substitution, including the room and retention terms. $\square$

Equation (4.1) distinguishes exported receiver cost from newly established source–receiver correlation. Defining shed cost as $-\Delta c_S$ gives an exact number, but identifying it with detected radiation or emitted physical energy requires an operational map. Ignoring the last correlation term would incorrectly assign every source cost decrement to the receiver's marginal.

Both extreme conversions have simple finite realisations. A controlled-NOT takes $|+0\rangle$ to $|\Phi^+\rangle$. Whole cost remains $2\log2$, marginal census cost falls from $2\log2$ to zero, and relational cost grows by the same amount. No external factor is needed. Conversely, swap a Bell pair with a two-cell blank environment. The source marginal census is zero before and after; its relational cost falls by $2\log2$, which appears as environment cost, with zero final source–environment mutual information. These examples exhibit silent redistribution and outward transfer without presuming any physical carrier species.

**Proposition 4.2 (Sharp-type and mixed-total accounts).** Fix the $a^k$-dimensional word space over an alphabet of size $a$, with its $k$-site tensor cut $\pi$. All words remain admitted. For the diagonal density uniform on a length-$k$ type class $T_p$, with empirical distribution $p$,
$$
C_\pi=kH(p)-\log|T_p|\le a\log(k+1).
\tag{4.2}
$$
No corresponding logarithmic bound holds for arbitrary mixtures over types: the equal mixture of the all-zero and all-one binary strings has $C_\pi=(k-1)\log2$.

*Proof.* Uniformity and permutation symmetry give every marginal law $p$, and joint entropy is $\log|T_p|$. Under the independent law $p^{\otimes k}$, every string of this type has probability $e^{-kH(p)}$. Omit zero-probability coordinates; types using them have zero mass. The empirical counts $m_i=kp_i$ are positive integers. For any other count vector $n$, choose $n_i>m_i$ and $n_j<m_j$. Moving one count from $i$ to $j$ multiplies the multinomial mass by
$$
\frac{n_i p_j}{(n_j+1)p_i}
\ge\frac{m_i+1}{m_i}>1,
$$
because $n_i\ge m_i+1$ and $n_j+1\le m_j$. Each move reduces the distance to $m$, so iteration proves maximality at $m$. There are at most $(k+1)^a$ types, hence the probability of this modal type is at least $(k+1)^{-a}$. Thus $|T_p|e^{-kH(p)}\ge(k+1)^{-a}$, yielding (4.2). In the binary mixture every marginal entropy is $\log2$ and the joint entropy is $\log2$, proving the second formula. $\square$

The uniformity condition is essential. Cardinality of an available support does not lower-bound the entropy of every distribution on it. A dynamics or reconstruction rule must actually produce the stated uniform type state before the logarithmic estimate applies. The type class here is the state's support within the full word space. Making it the entire admitted stage instead changes the reference capacities. The uniform joint cost is then zero. The general commuting-family account in [1, Theorem 1.21] retains the capacity correction. One must check the tensor-cut hypothesis in [1, Definition 1.22] on the new stage.

### 4.2 Protected patterns and shell response

For a core known to be the single pure line of [4, Proposition 2.5], no variable interior remains to be decoded. To ask whether the arrangement of interiors affects a shell we need alternatives. Keep the matched exchange of Theorem 1.1. Each core now consists of three three-level constituents. With $|\pi\rangle=|\pi(0)\pi(1)\pi(2)\rangle$ for permutations of $0,1,2$, take
$$
 |F\rangle=\frac1{\sqrt6}\sum_\pi\operatorname{sgn}(\pi)|\pi\rangle,\quad
 |H\rangle=\frac1{\sqrt3}\sum_{j=0}^2|jjj\rangle,\quad
 |T\rangle=\frac1{\sqrt6}\sum_\pi|\pi\rangle .
$$
Here $F$ is the complete three-fold. It is antisymmetric in every pair, while $H,T$ are symmetric and have disjoint support. Every single constituent has density $I_3/3$ for each of the three alternatives. For $F,T$ each letter occurs twice in a given slot and tracing the other slots kills distinct permutations. For $H$ the same conclusion follows from its three equal weights.

**Theorem 4.3 (Protected patterns and the exchange reading).** Let $P_i=|i\rangle\langle i|$ for these three patterns. Write $N=P_F\otimes I+I\otimes P_F$ for the fold count and $M=\sum_i P_i\otimes P_i$ for agreement of the two patterns, acting on the cores. Extend each by the identity when acting on the full stage. The whole exchange preserves every probability for $N$ and $M$. For an input diagonal in the ordered pattern pairs,
$$
 \Gamma=\sum_{ij}W_{ij}P_i\otimes P_j,\qquad W_{ij}\ge0,\qquad\sum_{ij}W_{ij}=1,
$$
the preserved agreement probability is exactly the parameter needed in Theorem 2.2,
$$
 r=\operatorname{Tr}(\Gamma V)=\operatorname{Tr}(\Gamma M)=\sum_i W_{ii}.
$$
For the two patterns $F,H$ this is $1-\Pr(N=1)$. With all three it is $1-\Pr(N=1)-W_{HT}-W_{TH}$.

*Proof.* The core exchange interchanges the two terms of $N$ and fixes every summand of $M$. Both commute with the generator in Theorem 1.1 and therefore with its action. On $|ij\rangle$ the expectation of $V$ is $|\langle i|j\rangle|^2$. Orthogonality gives the diagonal sum. The mismatched pairs either contain exactly one $F$ or are $HT,TH$, proving the last equality. $\square$

At $N=2$ the whole exchange retains both folds even while a shell changes. The single-constituent act of [4, Proposition 2.4] uses another cut and can reduce the old three-fold survival probability to $1/9$.

At $N=1$ the location of the fold depends on the preparation. For a diagonal input supported entirely on this sector all pairs disagree, so $r=0$ and the native act is stationary. Now prepare $(\sqrt3\,|FH\rangle+|HF\rangle)/2$ with the neutral shells of Proposition 1.2. Here $r=\sqrt3/2$ and $z=1/2$. At $t=\pi/\Delta(r/2)$ the unitary is the whole swap up to phase. The probability of a fold on the first side changes from $3/4$ to $1/4$ while $N$ stays equal to one.

Coherence can also change the shell response while the two core marginals stay fixed. Compare the equal mixture of $|FH\rangle,|HF\rangle$ with their coherent sum $(|FH\rangle+|HF\rangle)/\sqrt2$. Both have one fold and zero agreement. In the mixture $r=0$. The sum is a $+1$ eigenvector of $V$ and has $r=1$. The neutral mark is stationary in the first case and oscillates at angular rate $\log3$ in the second.

On the diagonal class a test of $M$ on independent preparations supplies the parameter for the neutral and oriented forecasts. Its probabilities need not be available to a reader restricted to one shell. The Lüders measurement with projections $M,I-M$ leaves the coherent sum above intact, since both terms have $M=0$.

**Recording both patterns.** Give a nine-level register $E$ orthonormal labels $|ij\rangle_E$ for $i,j\in\{F,H,T\}$ and prepare it independently in $|\omega\rangle=\tfrac13\sum_{ij}|ij\rangle_E$. On each core line $|ij\rangle$ let a controlled reflection $U$ interchange $|\omega\rangle$ and $|ij\rangle_E$ and fix the orthogonal complement of their span. Extend $U$ by the identity outside the nine core lines. Since $\langle\omega|ij\rangle_E=1/3$ for every pair, the ready expectation of $U$ is $1/3$ for any core state supported on these lines. Its weights are $2/3,1/3$. By [1, Lemma 1.26] the native act at extent $\pi/\log2$ gives, up to phase,
$$
 |ij\rangle|\omega\rangle\ \longmapsto\ |ij\rangle|ij\rangle_E .
$$
For a diagonal input $W$ the core state is unchanged. The register cost changes from $\log9$ to $\log9-H(W)$ and its mutual information with the core pair becomes $H(W)$, as in Theorem 4.1. For the coherent sum, tracing out $E$ leaves the equal mixture. The core pair and register each gain entropy $\log2$ and their mutual information becomes $2\log2$. A subsequent exchange acting only on the composites has $r=0$ and the neutral mark stays fixed.

Two mechanisms vary the rate. In [4, Construction 3.4] a nonuniform shell spectrum generates the rate while the pure core factorises. In Theorem 4.3 the shell inputs can remain identical in every preparation. It is the pairing of the interiors, through the weight of the whole exchange, that can then change the rate. The pure-core restriction of [4, Proposition 2.5] is respected in both cases.

### 4.3 Different rates at equal inventories

An inventory can miss information in two stages. First it can retain only the marginal costs. Even after adding their missing correlation cost, it can still fail to determine the response. To see which loss is involved, start with the account in Theorem 4.1. On a faithful tensor cut [1, Theorem 1.23] gives
$$
 dc_S(X)=\sum_i dc_{S_i}(X)+dC_\pi(X),\qquad
 dC_\pi(X)=\operatorname{tr}_S(XR_\pi).
$$
This answers a question about the derivative of the whole cost. In Theorem 1.1 the participating family is the exchange. Its derivative depends on the way a relation meets that particular test. We can hold both the marginal and the total costs fixed while changing the response.

<!-- keep 14 lines -->

**Construction 4.4 (Equal inventories and different neutral rates).** Use the three interior patterns of Theorem 4.3 in the order $F,H,T$. On the two cores take the diagonal preparations given by the following tables. In both preparations use the same independent shell pair of Theorem 2.2, with $a=0$ and $x>0$.
$$
 W_1=\frac1{48}
 \begin{pmatrix}2&8&1\\8&2&3\\1&3&20\end{pmatrix},
 \qquad
 W_2=\frac1{48}
 \begin{pmatrix}8&2&1\\2&8&3\\1&3&20\end{pmatrix}.
$$
The entire initial state of each composite, the spectrum of the entire stage and the total correlation across the two composites agree. The cores are mutually far in both preparations. Their neutral exchange rates are nevertheless $\log(5/3)$ and $\log(11/5)$.

*Verification.* The row and column sums are $p=(11,13,24)/48$ for each table. They determine each core marginal in the same fixed basis. The nine probabilities have been permuted, so the orthogonal joint mixtures have the same spectrum. Tensoring with identical shell inputs preserves this equality. The correlation cost across the two composites is $2H(p)-H(W)$, where $H$ is entropy of a probability list. This too is unchanged.

The three positive marginal eigenvalues are distinct. Every slice from the opposite core is a linear combination of $P_F,P_H,P_T$. The slices include the marginal and hence generate its spectral projections, including the kernel projection on adjoining the identity. This proves the two directed far conditions of [1, Definition 1.15]. The joint probability table is visible in a joint spectral test. Discarding the pairing of the records is an additional restriction.

The probability of two folds rises from $2/48$ to $8/48$. The total diagonal weights are $24/48$ and $36/48$. Thus Theorem 4.3 gives $r_1=1/2$ and $r_2=3/4$. Substitution in Theorem 1.1 with $z=1/2$ gives the two gaps. At extent one the fraction $1-X_B(1)/x$ of the mark transferred is respectively $\sin^2(\log(5/3)/2)$ and $\sin^2(\log(11/5)/2)$. These are approximately $6.38\%$ and $14.75\%$. The second rate is about $54.3\%$ larger at the same choice of extent unit. $\square$

![Two tables with identical marginal totals and permuted entries. Greater weight on the diagonal changes the transfer of a neutral mark.](figures/pairing.png)

*Figure VIII.3. The two preparations of Construction 4.4. Entries are counts in units of $1/48$. The diagonal is the question asked by the matched exchange on these preparations. The curves give the fraction transferred as extent increases. The labels at the right compare this fraction at extent one.*

For a general table of Theorem 4.3 put $r_{\rm ind}=\sum_i p_i^A p_i^B$ using the two marginal lists, and let $I_i^A,I_i^B$ indicate the corresponding labels. Then
$$
 r-r_{\rm ind}=\sum_i\operatorname{Cov}(I_i^A,I_i^B),\qquad
 s-s_{\rm ind}=\tfrac12(1+ab)(r-r_{\rm ind}).
$$
The first equality expands the diagonal sum. The second uses Theorem 2.2. Replacing either table above by the product of its margins would give $r_{\rm ind}=433/1152$ in both cases. The correction can have either sign. For two patterns with probabilities $2/3,1/3$ on both sides, diagonal agreement can range from $1/3$ to $1$ while independence gives $5/9$. For instance the off-diagonal entries can both be any $h\in[0,1/3]$, giving $r=1-2h$.

This is a quantitative far reading in the sense defined after Theorem 2.2. The arrangement of the correlations supplies predictive information beyond their amount. [1, Theorem 4.13] kept the initial state and family fixed and compared two extents with equal endpoint scalar accounts. Here we fix even the extent and change the initial pairing. Proposition 1.2 identifies the missing datum. Within the diagonal class one additional agreement probability suffices. For coherent inputs the counterexample in Theorem 4.3 shows why that particular shortcut fails.

### 4.4 Can the response recover the protected interior?

Suppose the two marginal lists and every uninterrupted shell law are known for the same matching. First restrict the input to the diagonal class of Theorem 4.3 on the ordered pairs of $F,H$. Let $f_A,f_B$ be the respective probabilities of $F$. Proposition 1.2 determines $|r|$, and here $r=W_{FF}+W_{HH}\ge0$. Inclusion and exclusion give
$$
 \Pr(N=2)=W_{FF}=\frac{r+f_A+f_B-1}{2}.
$$
The two margins then determine all other entries. On this class the rate of a neutral mark and the margins recover the complete initial table.

Allowing coherence changes the answer even with two patterns. The swap expectation gains the term $2\operatorname{Re}\langle FH|\Gamma|HF\rangle$ in addition to the two diagonal probabilities. Consider
$$
 \frac{|FF\rangle+|HH\rangle}{\sqrt2},\qquad
 \frac{|FH\rangle+|HF\rangle}{\sqrt2}.
$$
Both have marginal state $(P_F+P_H)/2$ on each side and both are fixed by the swap. Thus $r=1$ and every uninterrupted shell law agrees by Theorem 1.1. Yet the probability of two folds is $1/2$ in the first state and zero in the second.

Even within the diagonal class, a third pattern defeats reconstruction. In the order of Construction 4.4 take
$$
 W_3=\tfrac1{48}\begin{pmatrix}2&7&1\\8&1&2\\1&2&24\end{pmatrix},
 \qquad
 W_4=\tfrac1{48}\begin{pmatrix}1&7&2\\8&2&1\\2&1&24\end{pmatrix}.
$$
Both have row sums $(10,11,27)/48$, column sums $(11,10,27)/48$ and the same entries up to permutation. Every positive marginal eigenvalue is simple, so the far argument still applies. Now both diagonal sums are $27/48$. By Theorem 1.1 every uninterrupted shell law agrees for every shell input, yet the preserved probability of two folds is $2/48$ in one case and $1/48$ in the other. A core test distinguishes what no such shell trajectory can determine.

Taken together, the four tables locate two different losses. Passing to the separate states and total correlation loses a forecast in the first comparison. Retaining enough information for every shell forecast can still lose a fact about the protected interior in the second. The target of recovery in the fibre criterion matters even with the action and all extents fixed.

## 5. One source, two receivers and a clock

An orbital reading and an optical reading would be two experiments. To compare their sources we must supply the two couplings, register both replies and specify how the clock enters. The following controlled construction has its own hypotheses.

### 5.1 Two receivers coupled to one source

A finite common-source construction makes the response-map obligation concrete. Let the source be two qubits, with $Q=Z\otimes Z$, and let $B,L$ be two further qubits initially in $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. The source density $\sigma$ is arbitrary; put $m=\operatorname{Tr}(\sigma Q)$. All factors, ready states and tests are specified configuration data. We use the Pauli convention $Y|+\rangle=-i|-\rangle$. Choose $0<g<\pi/2$, $0<h<\pi$, and $u\ge0$.

**Theorem 5.1 (Uniform native common-source response).** For a fresh receiver $P$ and $0<a<\pi$, define
$$
A_a=\cos(a/2)X_P+\sin(a/2)QY_P,\qquad
\Delta_a=\log\frac{1+\cos(a/2)}{1-\cos(a/2)},\qquad
\tau_a=\frac\pi{\Delta_a}.
$$
Apply the native binary families generated by $A_g$ on $SB$ and $A_h$ on $SL$, at extents $\tau_g,\tau_h$. Follow them by the native family generated by $X_B$, at extent $u$. Put
$$
\Lambda_g=\log\frac{1+\cos g}{1-\cos g},\qquad
s=\sin g\sin(u\Lambda_g),\qquad t=\sin h.
$$
The signed outcomes $b,l$ of the terminal tests $-Z_B,Y_L$ have the joint law
$$
p_m(b,l)=\frac{1+mbs+mlt+blst}{4}.
$$
Consequently their means obey $t\mathbb E[b]=s\mathbb E[l]$. If the computational basis of $B$ is designated as two position labels, then
$$
p_B(1;u)=\frac12+\frac m2\sin g\sin(u\Lambda_g),
\qquad
2\sin h\,[p_B(1;u)-1/2]
=\sin g\sin(u\Lambda_g)\langle Y_L\rangle.
$$
The same families and extents implement these laws for every source density, including one correlated with a represented spectator whose resources are separately included.

*Proof.* Anticommutation gives $A_a^2=I$. Its ready-input expectation is $\cos(a/2)$, independent of the source. The two minimal projections of its binary algebra therefore have own probabilities $r_\pm=(1\pm\cos(a/2))/2$. By the native logarithmic convention its slope is a scalar plus $\Delta_a A_a/2$, and its terminal unitary at $\tau_a$ is a scalar times $iA_a$. On the ready subspace,
$$
A_a(|\psi\rangle|+\rangle)
=\cos(a/2)|\psi\rangle|+\rangle
-i\sin(a/2)Q|\psi\rangle|-\rangle
=e^{-iaQZ_P/2}(|\psi\rangle|+\rangle).
$$
This equality extends to mixed and entangled source inputs. The two source-to-probe families commute, and the second probe remains ready after the first act. A native family preserves its own restriction, so the displayed slopes remain the actual state-recomputed slopes during their acts.

Resolve $Q$ by $P_q=(I+qQ)/2$. Tracing the source removes all off-diagonal sector terms. The two probes are therefore a mixture, with weights $(1+qm)/2$, of product vectors $e^{-iqgZ_B/2}|+\rangle\otimes e^{-iqhZ_L/2}|+\rangle$. Their conditional Bloch vectors are $(\cos g,q\sin g,0)$ and $(\cos h,q\sin h,0)$. The body family has own probabilities $(1\pm\cos g)/2$, hence native unitary $e^{iu\Lambda_gX_B/2}$ up to phase. Its Heisenberg transport sends $Z_B$ to $Z_B\cos(u\Lambda_g)-Y_B\sin(u\Lambda_g)$. Conditional means of $b,l$ are thus $qs,qt$, giving
$$
p_m(b,l)=\sum_{q=\pm1}\frac{1+qm}{2}
\frac{1+bqs}{2}\frac{1+lqt}{2}.
$$
Expansion proves the law, its positivity and normalisation, and the stated identities. $\square$

On ready inputs the native act agrees with the controlled phase at the endpoint. Their paths can differ. The $L$ reading is the imaginary part of $\cos h+im\sin h$, whose phase, when defined, is $\operatorname{atan2}(m\sin h,\cos h)$ and can differ from $mh$.

The $B$ test measures probability transfer between cells without assigning distance, mass or physical time. At $s=0$ the division-free identity still holds. The position sign is then fair for every $m$, while a separate test gives $\langle Y_B\rangle=m\sin g\cos(u\Lambda_g)$, still sensitive to $m$. Archiving outcomes requires a register as in §4.2.

**Proposition 5.2 (Source information and scalar insufficiency).** The source effects are
$$
F_{bl}=\tfrac14[(1+blst)I+(bs+lt)Q].
$$
Their real span is $\operatorname{span}_{\mathbb R}\{I,Q\}$. At fixed gains two sources give the same law exactly when they have the same $m$. Neither the law nor the source cost determines the other. For $0<m\le1$, the sources $\rho_{\pm m}=(I\pm mQ)/4$ have identical cell marginals, spectra and endpoint cost ledgers, yet opposite nonzero optical means. At $u=\pi/(2\Lambda_g)$ their body-position changes are also opposite.

*Proof.* Theorem 5.1 gives $F_{bl}$ with sum $I$ and $l$-weighted sum $tQ$. Thus $m=\mathbb E[l]/t$ since $t>0$. Both $|00\rangle\langle00|$ and $\rho_1$, the equal mixture of $|00\rangle,|11\rangle$, have $m=1$. Their laws coincide, yet their entropies $0,\log2$ give source costs $\log4,\log2$ respectively.

Conversely, $\rho_m$ and $\rho_{-m}$ have eigenvalues $(1\pm m)/4$ of multiplicity two, cell marginals $I/2$ and source cost $C_m=\log2-H_{\mathrm{bin}}((1+m)/2)$ for binary entropy $H_{\mathrm{bin}}$. Both commute with $Q$, so the acts preserve each source marginal. The probe radii are
$$
r_B=\sqrt{\cos^2g+m^2\sin^2g},\qquad
r_L=\sqrt{\cos^2h+m^2\sin^2h}.
$$
Each probe has entropy $H_j=H_{\mathrm{bin}}((1+r_j)/2)$. Since the joint entropy remains the initial source entropy, the total correlation across $S,B,L$ is $H_B+H_L$. Thus
$$
c_{SBL}=C_m+2\log2
=C_m+(\log2-H_B)+(\log2-H_L)+(H_B+H_L).
$$
The final body act preserves the entropies. Every cost above is even in $m$, while the means $ms,mt$ are odd. Take $g=h=\pi/6$ and $u=\pi/(2\Lambda_g)$, so $s=t=1/2$. Then $\rho_{1/2}$ and $\rho_{-1/2}$ give means $(1/4,1/4)$ and $(-1/4,-1/4)$ respectively. $\square$

For sources that do not commute with $Q$, coherences can change. Theorem 5.1 still gives receiver covariance $(1-m^2)st$. Reusing the conserved $Q$ with fresh optical probes gives cross-round covariance $(1-m^2)\sin^2h$. Independent trials may therefore require source renewal as well as fresh probes. An uncoupled pure spectator of dimension $k$ adds $\log k$ to the whole cost with both responses fixed. Neither source identity nor cost selects the couplings.

### 5.2 Matching and preparing the boundary states

Matching shared boundary data can reduce an admitted capacity. It must be specified before applying a tensor ledger.

**Proposition 5.3 (Associative finite matching).** Suppose three region spaces have decompositions
$$
H_A=\bigoplus_qH_{A,q},\qquad
H_B=\bigoplus_{q,r}H_{B,qr},\qquad
H_C=\bigoplus_rH_{C,r},
$$
where the two charge resolutions on $B$ commute. Write $a_q=\dim H_{A,q}$, $b_{qr}=\dim H_{B,qr}$ and $c_r=\dim H_{C,r}$. Let $P_{A,q}$ and $P_{C,r}$ project onto the indicated summands. On $B$, $P^L_{B,q}$ projects onto $\bigoplus_r H_{B,qr}$ and $P^R_{B,r}$ onto $\bigoplus_q H_{B,qr}$. The agreement projections
$$
E_{AB}=\sum_qP_{A,q}\otimes P^L_{B,q}\otimes I_C,
\qquad E_{BC}=\sum_rI_A\otimes P^R_{B,r}\otimes P_{C,r}
$$
commute. Their product projects onto
$$
H^{\mathrm{match}}=
\bigoplus_{q,r}H_{A,q}\otimes H_{B,qr}\otimes H_{C,r},
\qquad d_{\mathrm{match}}=\sum_{q,r}a_qb_{qr}c_r.
$$
Either order of joining has the same canonical inclusion into the ambient tensor space. Simultaneous unitary transport of the projections, states, native families and tests preserves the complete probabilities and native extents.

*Proof.* Expand the product of the two projections. The middle resolutions commute, and distinct $(q,r)$ terms are orthogonal. Their ranks give the dimension formula. Both parenthesised joining maps send a sector tensor to the same ambient tensor, so they agree under the tensor associator. Conjugation preserves these products, trace pairings and spectral functional calculus; its algebra isomorphisms preserve own traces, own densities and native logarithmic slopes. $\square$

This is an inclusion theorem, not an existence or uniqueness theorem for a state with independently prescribed region marginals. Filtering an ambient state gives $E\rho E$, with success probability $\operatorname{Tr}(\rho E)$; it is different from an isometric encoding of an arbitrary state. Failed matching must remain in the experiment. Commutation is substantive: on one qubit, $E=|0\rangle\langle0|$, $F=|+\rangle\langle+|$, and $\rho=E$ give $FE\rho EF=F/2$, but $EF\rho FE=E/4$.

The charge-preserving regional algebras generate
$\mathcal D=\bigoplus_{q,r}B(H_{A,q}\otimes H_{B,qr}\otimes H_{C,r})$.
Its capacity is $d_{\mathrm{match}}$, while the active regional capacities need not multiply to that number. With $H(\rho_X)$ denoting entropy for the own trace of each algebra $X$, the commuting-family account reads
$$
c_{\mathcal D}=c_A+c_B+c_C+
\bigl(H(\rho_A)+H(\rho_B)+H(\rho_C)-H(\rho_{\mathcal D})\bigr)+
\log\frac{d_{\mathrm{match}}}{n_A n_B n_C}.
$$
The full matched matrix algebra also permits intersector operators. For a coherent matched density $\rho$, its cost exceeds the charge-preserving cost by $H(\Delta\rho)-H(\rho)\ge0$, where $\Delta$ is sector pinching. Equal capacity does not make the two admitted algebras identical.

**Proposition 5.4 (Native preparation of matched source labels).** Add two frame qubits $F_B,F_L$ and a clock qubit $C$ to Theorem 5.1. Prepare them independently of the source and receivers in the product state $|+\rangle_{F_B}|+\rangle_{F_L}|+\rangle_C$. On each fresh frame choose
$$
A_F=(X_F+QZ_F)/\sqrt2,\qquad
w_\pm=(1\pm1/\sqrt2)/2,\qquad
\tau_F=\pi/\log(w_+/w_-).
$$
The two native acts at $\tau_F$ encode the source by
$$
J_S|\psi\rangle=\sum_{q=\pm1}P_q|\psi\rangle
|q\rangle_{F_B}|q\rangle_{F_L},
\quad |+1\rangle=|0\rangle,\quad |-1\rangle=|1\rangle.
$$
The resulting matching constraints are $QZ_{F_B}=QZ_{F_L}=I$ on the encoded space. That space, including $B,L,C$, has dimension $32$ inside an ambient stage of dimension $128$. All three receiver acts of Theorem 5.1 preserve it and have the same logical probabilities. Only the two source-to-probe acts $A_g$ and $A_h$ involve $Q$. They may use $Z_{F_B}$ or $Z_{F_L}$, respectively, in place of the source $Q$.

*Proof.* The involution $A_F$ has actual ready expectation $1/\sqrt2$, so its own weights are $w_\pm$, and its native endpoint is conjugation by $A_F$. Since $(|+\rangle+q|-\rangle)/\sqrt2=|q\rangle$, this endpoint writes the indicated source label. The two frame acts commute. With identities on the remaining factors, $J^*J=I_{32}$ and
$$
JJ^*=\tfrac14(I+QZ_{F_B})(I+QZ_{F_L}).
$$
Every receiver generator commutes with both constraints, and $Z_{F_B}J=JQ=Z_{F_L}J$. Thus the logical and encoded native families intertwine and have identical own weights and extents. $\square$

The constraints hold at the preparation endpoints; they need not hold during preparation. The two source cells themselves are not constrained to have equal bits: doing so would force $Q=I$ and remove the source variable. Tracing out the frames pinches the original source by $\Delta_Q\sigma=\sum_qP_q\sigma P_q$, whereas the complete encoded state retains its spectrum and logical coherences. A logical operator changing $Q$ generally needs access to both frames. Static labels do not transmit a later source change without a further included interaction.

All five appended qubits began pure. The complete ambient cost is $\log128-H(\sigma)$. For any state supported on the matched space, changing to its intrinsic reference gives $c_{\mathrm{ambient}}-c_{\mathrm{matched}}=2\log2$. This is a reference-capacity conversion, not erasure of the frames' preparation cost. The complete tensor ledger retains the source, frames, receivers, clock and all their correlations.

### 5.3 Where the clock couples

The clock supplies a finite progression marker without being identified with physical proper time. The frame and receiver acts leave it in the independent state $|+\rangle_C$ of Proposition 5.4. Now choose $0<k<\pi$ and
$$
A_k=\cos(k/2)X_C+\sin(k/2)QY_C,\qquad
\Delta_k=\log\frac{1+\cos(k/2)}{1-\cos(k/2)}.
$$
This family preserves the matching constraints. Its actual own weights on the fresh clock are $(1\pm\cos(k/2))/2$, independently of the source and existing receivers.

**Proposition 5.5 (Complete clock-inclusive law).** At native extent $v$, put $\chi=v\Delta_k/2$ and
$$
x=1-2\sin^2(k/2)\sin^2\chi,\qquad
\alpha=x\cos\theta,\qquad
\beta=\sin k\sin^2\chi\sin\theta.
$$
The probability of $X_C=-1$ is $\sin^2(k/2)\sin^2\chi$, independent of the source and strictly increasing for $0<v<\pi/\Delta_k$. Reading instead $N_\theta=\cos\theta X_C+\sin\theta Y_C$, with outcome $z=\pm1$, gives
$$
p(b,l,z)=\sum_{q=\pm1}\frac{1+qm}{2}
\frac{1+bqs}{2}\frac{1+lqt}{2}
\frac{1+z(\alpha+q\beta)}2.
$$
Both clock outcomes are included. Put $D_z=1+z(\alpha+\beta m)$ and $N_z=m(1+z\alpha)+z\beta$. Then
$$
p(b,l,z)=\tfrac18[(1+blst)D_z+(bs+lt)N_z],
\qquad p(z)=D_z/2.
$$
When $D_z>0$, the conditional receiver law is Theorem 5.1 with $m$ replaced by $N_z/D_z\in[-1,1]$. In particular $t\mathbb E[b\mid z]=s\mathbb E[l\mid z]$.

*Proof.* Up to phase, the conditional native clock vector is
$$
|c_q(v)\rangle=
[\cos\chi+i\cos(k/2)\sin\chi]|+\rangle
+q\sin(k/2)\sin\chi|-\rangle.
$$
Its $X,Y$ means are $x,q\sin k\sin^2\chi$; the squared second coefficient gives the progression law and its positive derivative on the stated interval. Conditional on $q$, the three probe states are products. Tracing the source therefore gives the displayed joint law even for coherent source inputs. Its clock factors are valid binary probabilities because $|\alpha\pm\beta|\le1$. Expanding and summing $q$ gives $D_z,N_z$; their ratio is the posterior mean of $q$. If $D_z=0$, every probability in that branch vanishes, and only the undivided identity $t\mathbb E[b1_z]=s\mathbb E[l1_z]$ is asserted. $\square$

The whole construction has six supplied native acts: two matching preparations, two source-to-probe acts, one body continuation and one clock act. The monotone probability family calibrates extents over one interval; a single binary event is not an exact timestamp. Intermediate monitoring, autonomous triggering and clock renewal are further processes. For arbitrary coherent source input, discarding the three probes multiplies the encoded source's off-diagonal logical $Q$-sector blocks by $\cos g\cos h\,x$; that disturbance remains in the complete account.

**Proposition 5.6 (Clock selection can change the response relation).** Replace $Q$ in the clock family by the final body observable $M=-Z_B$, use its endpoint $v=\pi/\Delta_k$, and read $Y_C$. With $\kappa=\sin k$, the complete law is
$$
\widetilde p(b,l,z)=p_m(b,l)\frac{1+z\kappa b}{2}.
$$
It preserves the unconditional body–optical law but, when $1+z\kappa ms>0$, gives
$$
t\mathbb E[b\mid z]-s\mathbb E[l\mid z]
=\frac{z\kappa t(1-s^2)}{1+z\kappa ms}.
$$
For $m=0$, $g=h=k=\pi/6$, and $u=\pi/(2\Lambda_g)$, the $z=+1$ branch has probability $1/2$, means $1/2,1/8$, and discrepancy $3/16$.

*Proof.* The fresh clock again gives the same actual binary weights and native endpoint. Its control $M$ commutes with both terminal receiver tests and the matching constraints. Resolving $M$ gives the displayed law. The branch-weighted means are $(ms+z\kappa)/2$ and $t(m+z\kappa s)/2$, and the branch mass is $(1+z\kappa ms)/2$. Dividing and subtracting proves the formula and witness. $\square$

**Conditional means.** Fix a clock branch $z$ with nonzero success effect $H$ on the source. Let $E_B,E_L$ represent the unnormalised moments $\mathbb E_\rho[b1_z],\mathbb E_\rho[l1_z]$. For fixed real $a,b_0$,
$$
 \mathbb E_\rho[l\mid z]=a\,\mathbb E_\rho[b\mid z]+b_0
$$
holds for every source density with $\operatorname{Tr}(\rho H)>0$ exactly when $E_L=aE_B+b_0H$. Indeed, multiplying by the branch probability gives $\operatorname{Tr}[\rho(E_L-aE_B-b_0H)]=0$. All faithful densities qualify, so continuity gives the same equality on every pure state, forcing the operator to vanish. Proposition 5.5 gives $tE_B=sE_L$ even at $s=0$.

The individual signs can differ even when the conditional means agree. Take $s=t=1/2$ as in Proposition 5.2 and read $Y_C$ at $v=0$ in Proposition 5.5. The clock is fair and independent. On either branch both means equal $m/2$, yet $\mathbb E[bl\mid z]=st=1/4$ gives $\Pr(b\ne l\mid z)=3/8$.

### 5.4 Which tables admit a source clock?

Suppose the experiment supplies just the eight probabilities in Proposition 5.5. Do they permit **any** source-coupled realisation in this family when even the couplings are unknown? For each clock result use unnormalised observables

$$
(d_z,B_z,L_z,J_z)=
\sum_{b,l}p(b,l,z)(1,b,l,bl),\qquad J=\sum_zJ_z .
$$

There is no missing information. Inversion gives $4p(b,l,z)=d_z+bB_z+lL_z+blJ_z$. A zero-weight branch is retained as four zeros. On a source branch let $w_z=\mathbb E[q\,1_z]$. Conditional independence given $q$ gives

$$
 B_z=s w_z,\quad L_z=t w_z,\quad J_z=st\,d_z,\quad |w_z|\le d_z .
$$

The following result eliminates the entire latent realisation from the admission test.

**Theorem 5.7 (Admission of a source-coupled table).** Allow every source density, the full ranges of Theorem 5.1 and a freely chosen Proposition 5.5 clock test and extent, including extent zero. Given a nonnegative normalised binary table, first require

$$
|J|<1,\qquad J_z=Jd_z\quad\text{on both branches}.
$$

If $J=0$, require $B_z=0$ on both branches. If $J\ne0$, require that some real $x$ satisfy

$$
\boxed{\quad J^2<x\le1,\qquad
x B_z=J L_z,\qquad L_z^2\le x d_z^2\quad\text{for both }z.\quad}
$$

These conditions are necessary and sufficient. When some $B_z\ne0$ in the second case, $x=JL_z/B_z$ is uniquely determined by that branch. If all $B_z$ vanish, all $L_z$ must vanish and $x=1$ works. Thus no continuous parameter search is needed.

*Proof.* Necessity follows from the branch moments with $x=t^2$. For sufficiency take $t=\sqrt x$, $s=J/t$ in the second case, or $s=0,t=1$ in the first. Set $w_z=L_z/t$. In the first case $|L_z|\le d_z$ follows from positivity. Form the joint probabilities

$$
p(q,z)=(d_z+qw_z)/2 .
$$

They are nonnegative and sum to one. Use $m=\sum_z w_z$ and source $(I+mQ)/4$. The conditional means $r_q=\mathbb E[z\mid q]$ may be chosen arbitrarily in $[-1,1]$ on an absent sector. Take $\alpha=(r_++r_-)/2$, $\beta=(r_+-r_-)/2$. The product law now gives precisely the four observed moments per branch.

Every resulting coefficient is attainable. Choose $g$ with $|s|<\sin g<1$ and solve for a nonnegative $u$. Choose $h$ with $\sin h=t$. Put $A=\arccos r_+$, $B=\arccos r_-$. At the clock endpoint take $k=(A+B)/2$ and $\theta=(B-A)/2$. Then $\cos(\theta-k)=r_+$ and $\cos(\theta+k)=r_-$. If $k=0$ or $\pi$, the two desired means equal the same extreme sign. Use extent zero and an appropriately signed $X$ test. This finishes the realisation. $\square$

The theorem is about a single table. Fixing a clock or reusing couplings across experiments imposes further constraints.

**Theorem 5.8 (Exact separation and its limit).** No body-coupled table of Proposition 5.6 with $0<\kappa\le1$ belongs to the source-coupled family of Proposition 5.5. For $m\ne0$ its total variation distance to that family is positive. For $m=0$ its distance is zero.

*Proof.* Put $\Delta=\mathbb E[blz]-\mathbb E[bl]\mathbb E[z]$. Source coupling forces $\Delta=0$. Body coupling gives

$$
\Delta=\kappa mt(1-s^2).
$$

Each signed moment changes by at most twice the total variation distance, so the change of $\Delta$ is at most six times that distance. This proves a lower bound $|\Delta|/6$ when $m\ne0$.

Now $m=0$. Put $A=\mathbb E[bz]$ and $D=\mathbb E[lz]$. The body law gives $(J,A,D)=(st,\kappa,\kappa J)$. Every source law with fitted parameters $s',t'$ obeys $JA=(s')^2D$. For $J\ne0$ this forces $|s'|=1$, excluded. For $J=0$ the source test requires $A=0$, also impossible.

For approximation let $\sigma$ be the sign of $J$ or $+1$ at zero. Use source parameters

$$
m'=0,\quad s'_n=\sigma(1-1/n),\quad
t'_n=\begin{cases}|J|&J\ne0,\\1/n&J=0,\end{cases}
\quad\alpha'=0,\quad\beta'=\sigma\kappa,\qquad n\ge2.
$$

The source laws have only three possibly nonzero nonconstant sign moments, $s'_nt'_n,s'_n\beta',t'_n\beta'$, converging to $J,\kappa,\kappa J$ respectively. Binary inversion gives convergence of all eight probabilities. $\square$

For $m=0$, $s=t=\kappa=1/2$, the positive branch has mass $1/2$ and conditional means $1/2,1/8$. Proposition 5.6 establishes the calibrated discrepancy. The new comparison quantifies what survives **arbitrary refitting**. Exact exclusion alone supplies no positive experimental margin in this case.

<!-- keep 9 lines -->

**A calibration bound.** The constraint $|s'|\le S<1$ changes the balanced case. For any admissible rival source table $p'$ with this bound, let $\delta$ denote its total variation distance from a balanced body law $p$. Evaluate the source identity at the actual fitted number $a=(s')^2$,

$$
\begin{aligned}
\kappa|J|(1-S^2)&\le |JA-aD|\\
&\le |JA-J'A'|+a|D-D'|
\le 2(2+S^2)\delta .
\end{aligned}
$$

The intermediate inequality uses $J'A'=aD'$. The bound is informative for $J\ne0$. At $m=0$ and $s=t=\kappa=1/2$ an independent calibration $S=3/4$ gives $\delta\ge7/656$. If $J=0$, a positive lower bound on $t'$ can be used instead. Indeed $|A'|\le|s'|\le|J'|/t_{\min}$ then gives $\delta\ge\kappa/[2(1+1/t_{\min})]$.

**A withheld channel.** On a reference branch $r$ with $B_r\ne0$, keep the same probe couplings across trials. For a new preparation or another clock branch $v$ satisfying the same source contract, one obtains

$$
L_v=\frac{L_r}{B_r}B_v,\qquad J_v=Jd_v.
$$

The first relation uses no optical result from the new branch. The source, clock weighting and preparation bias can change. For example take $s=1/2,t=3/4$, a reference with $w_r=1/3$ and a new branch with $w_v=-1/5$. The observable reference readings are $1/6,1/4$. A new body reading $-1/10$ predicts $-3/20$ for the withheld optical reading. These are constructed moments of binary outcomes. For an actual test freeze the reference and check the residual $B_rL_v-L_rB_v$, including its sampling uncertainty.

The relation also shows what is missing. If every new preparation may refit $s,t$, the transport law is lost. If the supposedly common observation clock can select on the body itself, the test can fail. The evidence needed is a restriction on couplings and admission across trials. This is narrower than specifying every underlying interaction, and stronger than observing a common source in one fitted experiment.

### 5.5 A calibrated separation and a paired test

There is a way to test the balanced case without measuring the hidden source sign. Retain a reference preparation $r$ with nonzero bias and change the source for a trial $v$. Let
$$
B_r=\mathbb E[b_r],\quad L_r=\mathbb E[l_r],\quad
A_v=\mathbb E[b_v z_v],\quad D_v=\mathbb E[l_v z_v].
$$
The additional experimental hypothesis is that the two receiver responses keep their ratio, $s_r t_v=t_r s_v$. No individual gain need be known. This hypothesis can be examined on other biased preparations before looking at the trial clock correlations.

**Proposition 5.9 (Calibrated separation at zero bias).** Use Theorem 5.1 on the reference and Proposition 5.5 on the trial, with the stated response constraint. Then
$$
C=L_r A_v-B_r D_v=0 .
$$
Take $m_r=4/5$, $m_v=0$, $s_r=s_v=1/2$ and $t_r=t_v=3/4$. Compare a source clock with $(\alpha,\beta)=(0,4/5)$ and a body clock of Proposition 5.6 with $\kappa=2/5$. For the body clock $C=9/50$. With the reference means held fixed, its least total variation distance to the allowed trial source laws is $9/100$. Holding also $A_v=2/5$ raises that minimum to $9/40$.

*Proof.* The reference means are $m_rs_r,m_rt_r$. Conditional independence given $q$ in Proposition 5.5 gives $(A_v,D_v)=(s_v,t_v)\mathbb E[q_vz_v]$, proving the identity. The body coupling instead gives $(\kappa,\kappa s_vt_v)$. Here $(B_r,L_r)=(2/5,3/5)$. The seven nonconstant sign moments on the trial are

| Clock coupling | $b$ | $l$ | $z$ | $bl$ | $bz$ | $blz$ | $lz$ |
|---|---|---|---|---|---|---|---|
| Source | $0$ | $0$ | $0$ | $3/8$ | $2/5$ | $0$ | $3/5$ |
| Body | $0$ | $0$ | $0$ | $3/8$ | $2/5$ | $0$ | $3/20$ |

The last column alone differs. With $A_v$ fixed the constraint forces $D_v=3/5$. A sign mean varies by at most twice total variation, giving the lower bound $9/40$. Binary inversion gives the cell differences $9lz/160$ for source minus body, attaining it.

If $A_v$ can vary, the function $z(3b-2l)/5$ lies in $[-1,1]$ and has mean $C$. Its contrast gives the lower bound $9/100$. Keep the same gains and use a source clock with $\alpha=0,\ \beta=11/25$. The two moments are now $11/50,33/100$. Relative to the body law the cell differences are $9z(l-b)/400$. Their absolute sum is $9/50$, proving attainment. Theorem 5.7 supplies realisations of these source clocks. $\square$

Thus three questions about one balanced table have three answers. Unrestricted refitting has infimum zero by Theorem 5.8. Requiring the trial to preserve the gain ratio measured on the biased reference gives a positive margin. Keeping the measured body–clock correlation as well fixes the forecast for optical–clock agreement at $4/5$, against $23/40$ for the specified rival. All numbers are constructed. Both sign laws also have classical realisations.

![A source clock reads the common input. A body clock reads the first receiver. The distance infimum rises from zero to nine hundredths and then nine fortieths as measurements are held fixed.](figures/clock.png)

*Figure VIII.4. The arrows indicate conditional dependence in the two sign laws. At $m=0$, $s=1/2$, $t=3/4$ and $\kappa=2/5$, the right panel gives the infimum of the total variation distance from the body law to a source law. The open circle denotes an unattained infimum. Both positive minima use the reference in Proposition 5.9. The last also fixes $A_v=2/5$.*

<!-- keep 11 lines -->

**Uncertain reference readings.** Fix the preparations, sign conventions, admissible drift, losses, pairing, trial count and stopping rule before exposing the trial optical–clock correlation. Interleave fresh reference and trial runs. Retain both clock results. A missing sign requires a specified observation model or leaves this comparison inconclusive. For $N$ independent pairs with independent preparations within each pair use
$$
X_i=z_{v,i}(l_{r,i}b_{v,i}-b_{r,i}l_{v,i}).
$$
Then $\mathbb E X_i=C$ under the common run laws. Reference fluctuations enter the score directly, even when dividing by the estimated $B_r$ would be unstable. At $B_r=L_r=0$ the population identity has no separating power.

If the absolute systematic shift of the mean is bounded by $\delta$, the source hypothesis with the response constraint has rejection probability at most $\alpha_0$ under the rule
$$
|\overline X|>\delta+\sqrt{8\log(2/\alpha_0)/N}.
$$
Indeed $-2\le X_i\le2$, giving the two-sided Hoeffding bound [5]. Total variation errors at most $\eta_r,\eta_v$ on the independent run laws allow $\delta=4(\eta_r+\eta_v)$ by the product bound and score range. Any probability of failing to meet the budget must also be counted. Dependence across pairs would require a new sampling argument.

For planning, take $N=5000$, $\alpha_0=0.05$ and a hypothetical $\delta=0.01$. The cutoff $c$ is about $0.08683$. Under the displayed body rival with the same error allowance the one-sided miss bound is $\exp[-N(0.18-\delta-c)^2/8]$, about $0.0133$. A discrepancy challenges the combination of coupling, calibration transport and observation model. Passing this one comparison leaves the other requirements of Theorem 5.7 to be checked. Neither result by itself identifies the physical nature of the three receivers.

**What the comparison establishes.** A unitary transaction preserves the combined account of local and relational costs. The slopes of the readable cost describe comparisons of preparations. In Theorem 2.2 the slope on an exchange family also fixes a trajectory. The mark, the signed change and the distance of the shells are then three constrained readings of that trajectory. Proposition 1.2 shows what one calibrated mark recovers.

The two receivers in Theorem 5.1 instead have separately specified couplings. Proposition 5.5 and Proposition 5.6 show how conditioning on a clock can change the response. Theorem 5.7, Theorem 5.8 and Proposition 5.9 test which couplings can explain the resulting tables. A frequency in the first experiment is a parameter of a curve. A clock event in the second experiment is a random record. Substituting the first for the second would omit the joint probabilities needed for conditioning.

The two couplings in this construction are hypotheses of the experiment. To relate a clock to the original composite exchange itself, we now use its rate under a change of alignment.

## 6. Alignment, relative rates and the gravity comparison

Return to the matched composites. Rotate one interior and compare the resulting rate with the scalar motion at the same preparation. This gives a joint check on two readings before any identification with measured motion or light propagation.

### 6.1 Clock alignment and the quadratic response

A clock inferred from the mark can be studied before choosing a spatial interpretation. In the neutral trial of Theorem 2.2, $X_B(t)/x=[1+\cos(t\Delta_0)]/2$. This is a frequency read from trials at specified extents. Proposition 5.5 instead conditions on a clock event. We ask how the frequency varies under a small change of matching at one constituent. Keep the exchange itself fixed and prepare the second interior in a rotated state.

**Proposition 6.1 (Clock response to relative alignment).** In the diagonal class of Theorem 4.3 rotate only the first constituent of the second core by $U(v)=\exp A(v)$, with $A(v)w=v\times w$ in a chosen real three-dimensional basis. Let $d=\|v\|$ and let $r$ be the original agreement probability. All individual core constituents stay blank. The new core exchange expectation is
$$
 R(v)=r\left(\frac{1+2\cos d}{3}\right)^2 .
$$
Write $F_0(q)=[2\operatorname{atanh}(q/2)]^2$ and let $y(v)$ be the squared neutral angular frequency. Then
$$
\begin{aligned}
 y(v)&=F_0(R(v))=F_0(r)-A_r d^2+B_r d^4+O(d^6),\\
 A_r&=\tfrac{2r}{3}F_0'(r),\qquad
 B_r=\tfrac r6F_0'(r)+\tfrac{2r^2}{9}F_0''(r).
\end{aligned}
$$
Both coefficients are positive when $r>0$.

*Proof.* The last two sites in $F,H,T$ occupy orthogonal subspaces, respectively the antisymmetric subspace, the span of equal letters, and the symmetric subspace on unequal letters. They are untouched, so all crossed overlaps vanish. Each equal-label overlap is $\operatorname{Tr}U(v)/3$ by the one-site marginal. The eigenvalues of $A(v)$ are $0,\pm id$. Summing the squared overlaps with the given weights proves the formula for $R(v)$. After rotation Theorem 1.1 uses this overlap. The original fold count alone does not determine it.

The expansion of the squared trace factor is $1-2d^2/3+d^4/6+O(d^6)$. Apply the chain rule to $F_0$. Its derivative $8[2\operatorname{atanh}(r/2)]/(4-r^2)$ is positive and increasing for $0<r\le1$. This proves all assertions. $\square$

The matched rate determines $r$ and hence both coefficients with no second fit in these coordinates. At $r=3/4$ they are about $0.91748$ and $0.66797$. For a unit vector $e$ the following combination vanishes for a centred quadratic. Our exchange gives
$$
 y(2he)-4y(he)+3y(0)=12B_rh^4+O(h^6).
$$
The quadratic term measures the initial loss of agreement. The next term distinguishes the full calculation from a quadratic approximation once the rotation scale has been fixed independently. A nonlinear relabelling of that scale can alter the fourth-order coefficient.

### 6.2 A clock and a scalar probe on the same interiors

There is a direct consistency test between the gravity and Higgs comparisons. At each alignment keep the interior preparation, matching and unit of extent fixed across trials. Use the **neutral** binary mark of Theorem 2.2 with $ab=0$, for instance $a=0$, and the $n$-level scalar probe of Theorem 3.1. Their shell exchange expectations are $1/2$ and $1/n$. Taking the absolute gaps as the angular frequencies $\nu_2,\nu_n$ gives
$$
 \boxed{n\tanh(\nu_n/2)=2\tanh(\nu_2/2)=|R(v)|.}
$$
At a zero of $R(v)$ both marks are stationary. At $v=0$ the two tables of Construction 4.4 give $R(0)=1/2$ and $3/4$, respectively. The corresponding ternary frequencies are $\log(7/5)$ and $\log(5/3)$. At other alignments Proposition 6.1 supplies the rotation factor without a further rate fit.

For an oriented binary mark of frequency $\nu_{a,b}$, Theorem 2.2 gives $2\tanh(\nu_{a,b}/2)=(1+ab)|R(v)|$. For example, $R(0)=3/4$ and $ab=1/3$ give $\nu_{a,b}=\log3$, so the uncorrected binary reading is $1$. Dividing by $1+ab$ recovers $3/4$. Alternatively the two orientations of Proposition 2.7 recover the overlap by their sum $s_++s_-$. A failure of the calibrated comparison would challenge the common preparation, exchange or calibration.

At a nonzero rate the derivative of the second shell cost at the first meeting is $-\nu_n\Theta G_X(\Theta)$ by Theorem 3.1. With the mark and offset fixed, dividing its negative by $\nu_n\Theta$ recovers the unchanged local slope. Conversely one can change the marked direction while keeping the matched clock. These two interventions separate a change of rate from a change of scalar response. The spectral correlations hidden by a separate census of Construction 4.4 affect the former even when every one-body reading stays fixed.

**From a rate to a physical reading.** The three components of $v$ label rotations of a specified preparation. Their number follows from that choice. The expansion supplies a centred isotropic quadratic clock response in those variables. To use it as a clock comparison at different velocities one would have to identify the preparations with motions, fix a common time unit and determine how neighbouring clocks and optical records are related. A single scalar frequency does not specify those maps.

The far-force question therefore has two distinct parts. Construction 4.4 exhibits a discrepancy of two finite predictions at identical separate inventories. To identify such a discrepancy with orbital motion and a light-based census one needs two actual response maps on the same source, including transport and the conversion of a reading to a measured acceleration. The nonnegativity of cost cannot fix its sign. Even a gapless identity channel transmits no new disturbance between independent factors, as the distinction between conservation and propagation in [4, §3.4] illustrates.

The source and receiver law in Theorem 5.1 and Proposition 5.2 gives a finite position–quadrature comparison. Proposition 5.3 and Proposition 5.4 provide compatible boundary preparations. Proposition 5.5 and Proposition 5.6 test the choice of clock coupling. The remaining programme is to identify those finite response maps with orbital motion, optical propagation and the light-side census in a common physical geometry. Its targets include an acceleration onset, a deep-regime response law and a common scale across observations. The identities above neither solve those targets nor exclude additional physical degrees of freedom. For example, let $a(z)$ be a proposed acceleration scale, $\mathcal H(z)$ an expansion rate at redshift $z$ and $\kappa$ a fixed conversion factor. If $a(z)=\kappa\mathcal H(z)$ and $a(0)\ne0$, then $a(z)/a(0)=\mathcal H(z)/\mathcal H(0)$. The cancellation supplies a test of the proportionality once both scales have independent definitions.

### 6.3 A forecast from two orientations

Fix $x$, the matching and the two orientations of Proposition 2.7 before inspecting the neutral trial. Use a common extent $0<t\le1$ and the stated bounds $|ab|\le1/3$, $0\le r\le1$. The mark ratio is $\cos^2(t\Delta_\pm/2)$, with $0\le\Delta_\pm\le\log 5$. Thus each oriented interval, restricted to its attainable range, gives an interval $I_\pm$ for $s_\pm=\tanh(\Delta_\pm/2)$ by reversing the endpoints in the inversion.

Both orientations must admit the same $r$. Since $2s_\pm=r(1\pm ab)$ and both factors $1\pm ab$ are positive, the possible values under these interval constraints form
$$
 J_r=[0,1]\cap\frac{2I_+}{1+ab}\cap\frac{2I_-}{1-ab}.
$$
An empty intersection already rules out the common preparation. Otherwise, Proposition 1.2 gives the neutral forecast by evaluating $\cos^2(t\operatorname{atanh}(r/2))$ at the two ends of $J_r$, larger $r$ first.

For example, take $ab=1/3$, $I_+=[0.48,0.52]$ and $I_-=[0.24,0.25]$. The two constraints give $[0.72,0.78]$ and $[0.72,0.75]$, so the upper endpoint for $r$ is $0.75$. Replacing $I_-$ by $[0.27,0.28]$ gives $[0.81,0.84]$ and leaves no common value. Each orientation alone still admits a fit.

A neutral interval disjoint from the forecast challenges the specified matching, preparation and calibration together. At a separately fixed rotation scale Proposition 6.1 gives a further check through the small-angle residual.

<!-- new leaf -->

## Conclusion

In Construction 4.4 both marginal lists and the total correlation agree. The matching weights are $24/48$ and $36/48$. At extent one the two preparations transfer about $6.38\%$ and $14.75\%$ of the neutral mark. For an uninterrupted encounter Proposition 1.2 identifies the missing reading as $|r|$. At a restart Proposition 1.3 shows why the forecast also depends on which cores take part in the second contact.

The neutral clock determines the common overlap and hence the scalar frequency. At a positive offset and nonzero frequency the first-meeting derivative then determines the local slope. Interpreting either reading as a physical force requires the corresponding preparation, receiver and calibration. A discrepancy in the separate inventory alone supplies no additional generator.

Table VIII.1 separates five questions that can be asked about the same preparation.

| Reading | Held fixed | Inference and limit |
|---|---|---|
| Uninterrupted shell mark | Matched cut, neutral mark and $0<t\le1$ | One probability determines $\lvert r\rvert$. The sign of $r$ remains hidden. |
| Restarted exchange | First contact, shell state and next gap | Fresh cores start independent of the shells. Correlations with the old cores can persist outside the acting cut. The gap alone cannot predict the second contact. |
| Approach and signed cost | The two preparations of Proposition 2.7 with $r>0$ | At small positive extents both pairs approach. Shell $B$ gains cost for $a=2/3$ and loses it for $a=-2/3$. |
| Source or body clock | Balanced trial and biased reference means of Proposition 5.9 with $s_r t_v=t_r s_v$ | Preserving the gain ratio gives minimum distance $9/100$. Under free refitting the infimum is zero for $m_v=0$ and positive for $m_v\ne0$. |
| Alignment clock and scalar probe | Matching, neutral binary mark, scalar direction and positive offset | The neutral mark predicts the scalar frequency. At nonzero frequency the first-meeting derivative determines the local slope. |

*Table VIII.1. What each reading determines and which information it leaves open.*

<!-- new leaf -->

## Notation and proof guide

| Symbol | Meaning |
|---|---|
| $\mathcal A_S,\operatorname{tr}_S,n_S$ | Family algebra, own trace, own capacity |
| $H_S,\,c_S$ | Entropy and reference cost $c_S=\log n_S-H_S$ |
| $K_S=\log_+\rho_S$ | Logarithmic slope on the support, extended by zero |
| $\pi,\,C_\pi,\,R_\pi$ | Tensor cut, correlation cost, correlation operator |
| $r,\,z,\,s=rz$ | Core, shell and total exchange expectations in Chapter 1 |
| $W,\,W_0$ | Unitary transaction and work against the initial slope |
| $J$ | Conjugation in Chapter 2 or the moment $\mathbb E[bl]$ in Chapter 5 |
| $V,\,S,\,G=V\otimes S$ | Core, shell and whole exchanges on the matched cut |
| $A_v,\,D_v$ | Trial means of $bz$ and $lz$ for clock sign $z$ |
| $R(v),\,\nu_n$ | Rotated core overlap and angular frequency of the scalar probe |

The companion maps earlier identifiers to [printed results](proofs/addresses.tsv), [equations](proofs/equations.tsv) and [sections](proofs/sections.tsv). The kind of reference distinguishes Proposition 4.2 from equation (4.2) and §4.2. Bracketed references point to the bibliography.

### Results used from earlier volumes

| Volume | Results in that volume |
|---|---|
| III · Native Dynamics and Reachability | 1.6, 1.10, 1.11, 1.15, 1.21, 1.22, 1.23, 1.24, 1.25, 1.26, 1.29, 2.1, 3.1, 3.2, 3.5, 3.6, 3.7, 3.8, 3.9, 3.10, 4.8, 4.9, 4.12, 4.13 |
| IV · Records and Prediction | 1.2, 1.3, 1.14, 2.1, 2.2, 4.3, 4.7, 4.8 |
| V · Persistence, Formation and Release | 3.7, 4.1, 5.1, 5.2, 5.3, 5.4, 5.5, 5.6, 5.7, 6.1, 6.2, 6.3, 6.4, 8.1 |
| VII · The Organisation of Matter | 2.4, 2.5, 3.4, 3.5, 4.3, 4.4, 5.3, 5.4 |

The [prerequisite table](proofs/prerequisites.tsv) gives the kind and title of each result. The metric comparison also uses [2, §1.6] and [2, §2.4]. The distinction between conservation and propagation is discussed in [4, §3.4].

<!-- new leaf -->

## Formal verification

| Record in the companion | Scope |
|---|---|
| `lean/` and `proofs/modules.tsv` | One local module and 301 earlier modules. Volumes I, II, III, IV, V and VII contribute 31, 216, 34, seven, nine and four respectively. |
| Audit in `proofs/` (`verification.json`) | Replay covers 12,564 logical declarations across 302 modules, including definitions and generated terms. The audit also checks 15 paths through types or proof terms. |
| `proofs/Statements.md` | Exact types and axiom dependencies of 49 selected Lean theorems. |
| `proofs/selection.tsv` | Forty-seven selections support steps in 19 numbered results. Two more concern the comparison in Chapter 6. |
| `examples/checks.py` | Finite checks of shell exchange, scalar profiles, clock calibration, interval forecasts and the figures. |

*Table VIII.2. Scope of the formal and computational checks. Each module is counted once.*

The [proof guide](proofs/README.md) identifies the statements checked in Lean. For instance, the trace calculation in Theorem 1.1 has formal support. The written proof supplies the logarithmic rate. In Chapter 5 the formal checks cover identities and bounds for the sign laws. The algebraic example with $s=t=1$ lies outside the range $|s|<1$ of Theorem 5.1. Proposition 5.2 exhibits the same separation at the attainable gains $s=t=1/2$.

Ten numbered results rely on written arguments without a separate Lean selection. These include the inverse test in Proposition 1.2, the curvature minimum in Proposition 2.6 and the type-class estimate in Proposition 4.2.

## Index of results

See the [local result index](results.csv) for source lines and printed pages.

<!-- result index -->

## References

1. S. Yaman, *Native Dynamics and Reachability*, The Mathematics of Relational Organisation, Volume III, review edition, December 2026. [doi:10.5281/zenodo.25219003](https://doi.org/10.5281/zenodo.25219003).

2. S. Yaman, *Records and Prediction*, The Mathematics of Relational Organisation, Volume IV, review edition, December 2026. [doi:10.5281/zenodo.25220276](https://doi.org/10.5281/zenodo.25220276).

3. S. Yaman, *Persistence, Formation and Release*, The Mathematics of Relational Organisation, Volume V, review edition, December 2026. [doi:10.5281/zenodo.25221016](https://doi.org/10.5281/zenodo.25221016).

4. S. Yaman, *The Organisation of Matter*, The Mathematics of Relational Organisation, Volume VII, review edition, December 2026. [doi:10.5281/zenodo.25242311](https://doi.org/10.5281/zenodo.25242311).

5. W. Hoeffding, “Probability Inequalities for Sums of Bounded Random Variables,” *Journal of the American Statistical Association* **58**(301), 13–30 (1963), Theorem 2. [doi:10.1080/01621459.1963.10500830](https://doi.org/10.1080/01621459.1963.10500830).

## Data availability

Run `make examples` to check the reduced exchange, scalar and alignment laws, the four interior tables, the calibrated clock tests and the values plotted in the figures. No new experimental data are reported. See the [source repository](https://github.com/Mathematics-of-Relational-Organisation/composite-exchange-and-force-readings) for the files and instructions.

**Formal companion DOI**  [10.5281/zenodo.25243844](https://doi.org/10.5281/zenodo.25243844)

## Publication details

**Serdar Yaman** · [ORCID 0009-0005-8060-5126](https://orcid.org/0009-0005-8060-5126)

Volume VIII · Review edition · December 2026 · v1.0.0

**Manuscript DOI**  [10.5281/zenodo.25243817](https://doi.org/10.5281/zenodo.25243817)

**Authorship and use of AI**

Serdar Yaman developed the framework, chose the research questions and directed the work. He used large language models and AI agents extensively to develop and refine mathematical definitions, theorem statements and proofs, to produce the Lean formalisations and to draft and revise the text. The author takes responsibility for the mathematics, software and interpretations.

**Rights and permissions**

© 2026 Serdar Yaman. All rights reserved.

Readers may download and read this review edition for personal use. This permission excludes redistribution, republication and sale, including print-on-demand copies. Applicable legal exceptions and independent platform permissions remain unaffected.

Only the original Lean 4 and Python source code is licensed under Apache 2.0. Third-party material retains its own terms.
