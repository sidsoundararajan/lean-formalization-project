We prove Gross–Wilson, Lemma 3.1(b): for $\epsilon > 0$ and $p = (u, y)$ in the domain with $y \neq 0$,

$$V_0(u,y) = -\frac{1}{4\pi\epsilon}\log|y|^2 + \sum_{m\neq 0}\frac{1}{2\pi\epsilon}\, e^{2\pi i m u/\epsilon}\, K_0\!\left(\frac{2\pi|m||y|}{\epsilon}\right),\qquad K_0(x) = \int_0^\infty e^{-x\cosh t}\,dt .$$

The proof uses Lemma 3.1(a), which is proved separately; its proof is included in the same file.

**Idea.** Fix $y$ with $\rho = |y| > 0$. The function $F(u) = V_0(u,y)$ is continuous and $\epsilon$-periodic, so it equals its Fourier series as soon as the Fourier coefficients are summable. The coefficients are computed from the partial sums $T_j$. Uniform convergence on $[0,\epsilon]$ lets the limit pass through the integral, and periodicity turns the sum over translates into one integral over a growing interval.

**Step 1 (periodicity).** $T_j(u+\epsilon) - T_j(u) = \frac{1}{4\pi}\big(r(u+(j+1)\epsilon) - r(u-j\epsilon)\big)$ with $r(v) = (v^2+\rho^2)^{-1/2}$, by telescoping. The right side tends to $0$, so $F(u+\epsilon) = F(u)$.

**Step 2 (Fourier integrals of $T_j$).** With $e_m(u) = e^{-2\pi i m u/\epsilon}$, periodicity of $e_m$ gives $\int_0^\epsilon e_m(u)\,r(u+n\epsilon)\,du = \int_{n\epsilon}^{(n+1)\epsilon} e_m r$, and summing over $|n|\le j$,

$$\int_0^\epsilon e_m T_j = \frac{1}{4\pi}\left(\int_{-j\epsilon}^{(j+1)\epsilon} e_m(v)\,r(v)\,dv - \Big(\sum_{|n|\le j} a_{|n|}\Big)\int_0^\epsilon e_m\right).$$

By Lemma 3.1(a), $T_j \to F$ uniformly on $[0,\epsilon]$, so the left side tends to $\epsilon\,\hat F(m)$.

**Step 3 ($m \neq 0$).** Here $\int_0^\epsilon e_m = 0$. The integral over $[j\epsilon,(j+1)\epsilon]$ is at most $1/j$, and with $c = -2\pi m/\epsilon$,

$$\int_{-R}^{R} \frac{e^{icv}}{\sqrt{v^2+\rho^2}}\,dv = 2\int_0^{\operatorname{arsinh}(R/\rho)} \cos(|c|\rho\sinh t)\,dt \;\longrightarrow\; 2K_0(|c|\rho),$$

by the substitution $v = \rho\sinh t$ and the classical identity $\int_0^\infty \cos(x\sinh t)\,dt = K_0(x)$. That identity comes from Cauchy's theorem for $z \mapsto e^{ix\sinh z}$ on the rectangle $[0,R]\times[0,\pi/2]$. On the top edge, $\sinh(t+i\pi/2) = i\cosh t$, which gives $e^{-x\cosh t}$. The left edge is real, so it contributes nothing to the real part. The right edge has modulus $e^{-x\cosh R\sin\theta}$ and tends to $0$ by dominated convergence. Hence $\hat F(m) = \frac{1}{2\pi\epsilon}K_0(2\pi|m|\rho/\epsilon)$.

**Step 4 ($m = 0$).** $\int_a^b r = \operatorname{arsinh}(b/\rho) - \operatorname{arsinh}(a/\rho)$ and $\epsilon\sum_{|n|\le j}a_{|n|} = 2(-\gamma+\log 2\epsilon) + 2H_j$. Using $\operatorname{arsinh} z - \log 2z \to 0$, $H_j - \log j \to \gamma$ and $\log(j+1) - \log j \to 0$,

$$\operatorname{arsinh}\frac{(j+1)\epsilon}{\rho} + \operatorname{arsinh}\frac{j\epsilon}{\rho} - \epsilon\sum_{|n|\le j}a_{|n|} \;\longrightarrow\; -\log\rho^2,$$

so $\hat F(0) = -\frac{1}{4\pi\epsilon}\log\rho^2$.

**Step 5 (summability and conclusion).** For $0 < x_0 \le x$, $K_0(x) \le e^{-(x-x_0)}K_0(x_0)$ because $\cosh \ge 1$. So $|\hat F(m)| \le C e^{-\alpha|m|}$ with $\alpha = 2\pi\rho/\epsilon$, which is summable. A continuous periodic function with summable Fourier coefficients equals its Fourier series at every point. Evaluating at $u$ and separating the $m=0$ term gives the formula.
