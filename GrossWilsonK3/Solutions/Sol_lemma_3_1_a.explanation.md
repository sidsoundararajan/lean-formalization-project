We prove Gross–Wilson, Lemma 3.1(a): for every $\epsilon > 0$ the partial sums

$$T_j(u,y) = \frac{1}{4\pi}\sum_{n=-j}^{j}\left(\frac{1}{\sqrt{(u+n\epsilon)^2+|y|^2}} - a_{|n|}\right)$$

converge locally uniformly on $D\times\mathbb{R}\setminus\{0\}\times\epsilon\mathbb{Z}$, and the limit $V_0$ is harmonic there.

**Idea.** Write $c_n = (n\epsilon,0,0)$, so the $n$-th term is $\frac{1}{4\pi}\left(\|p+c_n\|^{-1} - a_{|n|}\right)$. On a bounded set $\|p\|\le R$, every term with $|n|\epsilon \ge 2R$ is controlled by $1/n^2$. The same holds for its first and second derivatives. So the series and its first two derivative series converge locally uniformly (Weierstrass M-test), and the limit is $C^2$ with Laplacian the limit of the Laplacians, which is $0$.

**Step 1 (pairing).** $\sum_{n=-j}^{j}\varphi_n = \sum_{k=0}^{j}\psi_k$ with $\psi_0 = \varphi_0$ and $\psi_k = \varphi_k + \varphi_{-k}$. This gives index-$\mathbb N$ partial sums $\sum_{k<j+1}\psi_k$.

**Step 2 (the kernel).** For $x \ne 0$ in $\mathbb R^3$, $r(x) = \|x\|^{-1}$ has

$$Dr(x) = -\|x\|^{-3}\langle x,\cdot\rangle,\qquad D^2r(x)(v,w) = 3\|x\|^{-5}\langle x,v\rangle\langle x,w\rangle - \|x\|^{-3}\langle v,w\rangle,$$

so $\|Dr(x)\| \le \|x\|^{-2}$ and $\|D^2r(x)\| \le 4\|x\|^{-3}$. The trace of $D^2 r(x)$ over the standard basis is $3\|x\|^{-5}\|x\|^2 - 3\|x\|^{-3} = 0$.

**Step 3 (bounds).** If $\|p\| \le R$ and $|n| = k$ with $k\epsilon \ge 2R$, then $\|p+c_n\| \ge k\epsilon/2$ and $\big|\|p+c_n\| - k\epsilon\big| \le R$. Since $a_k = 1/(k\epsilon)$,

$$\left|\|p+c_n\|^{-1} - (k\epsilon)^{-1}\right| \le \frac{2R}{(k\epsilon)^2}.$$

The derivative terms are bounded by $4/(k\epsilon)^2$ and $32/(k\epsilon)^3$. All three bounds are summable in $k$.

**Step 4 (locally uniform convergence).** A compact $K$ inside the domain lies in some ball $\|p\|\le R$. The eventual bounds of Step 3 and the M-test give uniform convergence on $K$ of the three series. In $\mathbb R^3$ this is locally uniform convergence on the open domain, which is open because the excluded set $\{y=0,\ \sin(\pi u/\epsilon)=0\}$ is closed. In particular $V_0$, defined as the pointwise limit, equals the sum $S_0$ of the series on the domain. This proves the first claim.

**Step 5 (harmonicity).** Every point $p$ of the domain has $p + c_n \neq 0$ for all $n$. So the partial sums are differentiable, with derivatives the partial sums of the derivative series. The theorem on derivatives of locally uniform limits, applied twice, gives $DS_0 = G_1$ and $DG_1 = G_2$ on the domain, where $G_1, G_2$ are the sums of the derivative series. $G_2$ is continuous as a locally uniform limit of continuous maps, so $S_0$ is $C^2$. Finally

$$\Delta S_0(p) = \sum_i G_2(p)(e_i,e_i) = \lim_j \sum_{k\le j}\sum_i \psi_k''(p)(e_i,e_i) = 0$$

by the trace identity of Step 2. Since $V_0 = S_0$ near $p$, $V_0$ is harmonic at $p$.
