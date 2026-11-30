We prove Gross–Wilson, Lemma 3.1(c): there is a constant $C$ such that for every $0 < r_0 < 1$ there is $\epsilon_0 > 0$ with

$$\left|V_0(u,y) + \frac{1}{4\pi\epsilon}\log|y|^2\right| \le \frac{C}{\epsilon}\,e^{-2\pi|y|/\epsilon}\qquad\text{whenever } 0<\epsilon<\epsilon_0,\ |y| > r_0 .$$

The proof uses Lemma 3.1(b), which is imported from the platform.

**Idea.** By Lemma 3.1(b), the left side is the modulus of the Bessel series $\sum_{m\ne0}\frac{1}{2\pi\epsilon}e^{2\pi i m u/\epsilon}K_0(2\pi|m||y|/\epsilon)$. Each Bessel term decays like $e^{-|m|x}$ with $x = 2\pi|y|/\epsilon$, and once $x \ge 1$ the whole sum is a constant multiple of its first term's decay $e^{-x}$.

**Constants.** Take

$$C = \frac{K_0(1)}{2\pi}\sum_{m\in\mathbb Z} e^{2-|m|},\qquad \epsilon_0 = 2\pi r_0 .$$

$C$ does not depend on $r_0$. If $\epsilon < \epsilon_0$ and $|y| > r_0$, then $x = 2\pi|y|/\epsilon > 2\pi r_0/\epsilon > 1$.

**Step 1 (Bessel bound).** For $0 < x_0 \le x$, $K_0(x) \le e^{-(x-x_0)}K_0(x_0)$, since $-x\cosh t \le -(x-x_0) - x_0\cosh t$ because $\cosh t\ge1$. With $x_0 = 1$ and $m \ne 0$, $x \ge 1$, and using $(x-1)(|m|-1)\ge 0$,

$$K_0(x|m|) \le e^{1-x|m|}K_0(1) \le K_0(1)\,e^{2-|m|}\,e^{-x}.$$

**Step 2 (summing).** The $m$-th term of the series has modulus $\frac{1}{2\pi\epsilon}K_0(x|m|)$, because $|e^{2\pi i m u/\epsilon}| = 1$. Hence

$$\left|V_0 + \frac{1}{4\pi\epsilon}\log|y|^2\right| \le \sum_{m\ne0}\frac{K_0(x|m|)}{2\pi\epsilon} \le \frac{K_0(1)\,e^{-x}}{2\pi\epsilon}\sum_{m\in\mathbb Z}e^{2-|m|} = \frac{C}{\epsilon}\,e^{-2\pi|y|/\epsilon}.$$

The comparison series is summable, so all sums converge and the termwise bound passes to the sums.
