We prove Gross–Wilson, Lemma 3.1(d). Let $0 < r \le 1$ and let $f$ be harmonic on the disc $D_r$, continuous on its closure, with

$$g(y) := f(y) - \frac{1}{4\pi}\log|y|^2 > 0 \qquad (0 < |y| \le r).$$

Then there is $\epsilon_0 > 0$ such that $V_0 + f(y)/\epsilon > 0$ on $\{|y| < r\}$ (off the lattice points) for all $0<\epsilon<\epsilon_0$. The proof uses Lemmas 3.1(a) and 3.1(b), imported from the platform.

**Idea.** Write $E = V_0 + \frac{1}{4\pi\epsilon}\log|y|^2$, so that

$$\epsilon\left(V_0 + \frac{f(y)}{\epsilon}\right) = g(y) + \epsilon E .$$

Where $2\pi|y|/\epsilon \ge 1$, the Bessel series of Lemma 3.1(b) gives $|\epsilon E| \le C e^{-2\pi|y|/\epsilon}$ with an absolute constant $C$, the estimate behind Lemma 3.1(c). Closer to the axis, $E$ is unbounded, and we use monotonicity in $|y|$ instead.

**Step 1 (monotonicity).** For fixed $u$, every term $1/\sqrt{(u+n\epsilon)^2+|y|^2}$ of $T_j$ decreases in $|y|$, and the constants $a_{|n|}$ do not depend on $y$. Passing to the limit (Lemma 3.1(a)), $V_0(u,y) \ge V_0(u,y')$ whenever $|y| \le |y'|$.

**Step 2 (constants).** Let $M$ bound $|f|$ on $\overline{D_r}$. Choose

$$r_0 = \min\big(r/2,\ e^{-2\pi(C+M+1)}\big),\qquad m = \min_{r_0\le|y|\le r} g(y) > 0,$$

where $m$ exists and is positive by compactness of the annulus and the hypothesis on $g$. Take

$$\epsilon_0 = \min\Big(2\pi e^{-2\pi(C+M+1)},\ \frac{2\pi r_0 m}{C+1}\Big).$$

**Step 3 ($|y| \le \epsilon/2\pi$).** Let $y'$ have $|y'| = \epsilon/2\pi$. The Bessel estimate at $y'$ and Step 1 give

$$\epsilon V_0(u,y) \ge \epsilon V_0(u,y') \ge -C - \frac{1}{4\pi}\log\frac{\epsilon^2}{4\pi^2} > -C + (C+M+1),$$

since $\epsilon/2\pi < e^{-2\pi(C+M+1)}$. As $f(y) \ge -M$, the sum $\epsilon V_0 + f(y) > 1 > 0$.

**Step 4 ($\epsilon/2\pi < |y| < r_0$).** Here $|\epsilon E| \le C$ and $-\frac{1}{4\pi}\log|y|^2 \ge -\frac{1}{4\pi}\log r_0^2 \ge C+M+1$. So $g(y) + \epsilon E \ge -M + (C+M+1) - C = 1$.

**Step 5 ($r_0 \le |y| < r$).** Here $g(y) \ge m$. With $X = 2\pi|y|/\epsilon$, $e^{-X}(1+X) \le 1$ gives

$$C e^{-X} \le \frac{C+1}{X} \le \frac{(C+1)\epsilon}{2\pi r_0} < m,$$

so $g(y) + \epsilon E > 0$.

In every case $\epsilon(V_0 + f/\epsilon) > 0$, hence $V_0 + f/\epsilon > 0$.
