We reduce Gross–Wilson, Proposition 2.8, to two child lemmas, following the paper's proof. The child lemmas are Harnack's inequality in $\mathbb{R}^3$ (`GrossWilsonK3.harnack_E3`) and the Gibbons–Hawking coordinates of an $S^1$-invariant Ricci-flat metric in canonical form (`GrossWilsonK3.gibbonsHawking`).

**Statement.** Let $g_i = (W_i, b_i)$ be $S^1$-invariant Ricci-flat metrics in canonical form over the disc $B$ of radius $R$, with every fibre of volume $\epsilon_i \to 0$, and let $R_0 < R$. Then $W_i \to 0$ uniformly over $|y| < R_0$, and for each fixed $y_0 \in B$, $\epsilon_i^{-1} W_i(\cdot, y_0)\operatorname{Im}\tau(y_0) \to 1$ uniformly.

**What the child lemmas assert.** For each $i$, `gibbonsHawking` gives a coordinate $u_i$ and a function $V_i$ on $B\times\mathbb{R}$ with the following properties:
* $V_i$ is harmonic and positive.
* $V_i$ is $\epsilon_i$-periodic in the last variable.
* $W_i(x,y)\,V_i(y,u_i(x,y)) = 1$.
* $\int_0^{\epsilon_i} V_i(y,s)\,ds = \operatorname{Im}\tau(y)$.

`harnack_E3` gives, for $V>0$ harmonic on $B(c,\rho)$ and $d = |q-c| < \rho$,

$$\frac{\rho(\rho-d)}{(\rho+d)^2}\,V(c) \le V(q) \le \frac{\rho(\rho+d)}{(\rho-d)^2}\,V(c).$$

**Step 1 (preliminaries).** Since $V_i>0$ and $\int_0^{\epsilon_i}V_i = \operatorname{Im}\tau > 0$, we have $\epsilon_i > 0$. On each fibre $y$, the continuous function $s \mapsto V_i(y,s)$ has average $\operatorname{Im}\tau(y)/\epsilon_i$ over $[0,\epsilon_i]$. By the intermediate value theorem, it takes that value at some point $t$. By periodicity, every value $V_i(y,s)$ is also attained at some $s'$ with $|s'-t| < \epsilon_i$.

**Step 2 ($W_i\to0$ over $B_0$).** Put $R_1 = (R_0+R)/2$ and let $t$ be an average point over $y=0$, so $V_i(0,t) = \operatorname{Im}\tau(0)/\epsilon_i$. For $|y|<R_0$, move the point $(y,u_i(x,y))$ to $(y,s')$ with $|s'-t|<\epsilon_i$. When $\epsilon_i < R_1 - R_0$, its distance $d$ from $(0,t)$ is less than $R_1$. Harnack's inequality on the ball of radius $R$ about $(0,t)$, which lies in $B\times\mathbb{R}$, gives

$$V_i(y,s') \ge \frac{R(R-d)}{(R+d)^2}\,\frac{\operatorname{Im}\tau(0)}{\epsilon_i} \ge \kappa\,\frac{\operatorname{Im}\tau(0)}{\epsilon_i},\qquad \kappa = \frac{R(R-R_1)}{4R^2},$$

so $W_i(x,y) = 1/V_i(y,s') \le \epsilon_i/(\kappa\operatorname{Im}\tau(0)) \to 0$ uniformly.

**Step 3 (fixed fibre).** Let $\rho = R - |y_0|$ and let $t$ be an average point over $y_0$. For any $x$, move $(y_0, u_i(x,y_0))$ to $(y_0,s')$ at distance $d = |s'-t| < \epsilon_i$ from the centre. The ball $B((y_0,t),\rho)$ lies in $B\times\mathbb{R}$, so Harnack's inequality gives

$$\frac{(\rho-d)^2}{\rho(\rho+d)} \le \frac{V_i(y_0,t)}{V_i(y_0,s')} = \epsilon_i^{-1}W_i(x,y_0)\operatorname{Im}\tau(y_0) \le \frac{(\rho+d)^2}{\rho(\rho-d)}.$$

Both bounds are continuous in $d$ and equal $1$ at $d=0$. Since $d < \epsilon_i \to 0$ uniformly in $x$, the middle term tends to $1$ uniformly.
