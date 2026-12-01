"""Publish the two child lemmas used by the Proposition 2.8 reduction."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tools.p2m import api

def parts(path, name):
    s = open(path).read()
    pre = s[:s.index("namespace GrossWilsonK3")].strip()
    body = s[s.index("namespace GrossWilsonK3"):]
    body = re.sub(r"/--.*?-/\n", "", body, flags=re.S)  # docstring kept out of the formal statement
    return pre, body.strip()

TAGS = ["k3-surfaces", "kahler-geometry", "harmonic-functions"]
probs = []
pre, fs = parts("Theorems/Thm_GrossWilsonK3_harnack_E3.lean", "harnack_E3")
probs.append(dict(
    theorem_name="GrossWilsonK3.harnack_E3",
    theorem_title="Harnack's inequality for positive harmonic functions on a ball in $\\mathbb{R}^3$",
    formal_statement=fs, preamble=pre,
    natural_language_statement=(
        "Let $V$ be a harmonic function on the open ball $B(c,R)\\subset\\mathbb{R}^3$ with $V>0$ on the ball. "
        "Then for every $x\\in B(c,R)$, writing $d=|x-c|$,\n\n"
        "$$\\frac{R(R-d)}{(R+d)^2}\\,V(c)\;\\le\;V(x)\;\\le\;\\frac{R(R+d)}{(R-d)^2}\\,V(c).$$\n\n"
        "This is the sharp Harnack inequality in dimension $n=3$ (the general form has $R^{n-2}(R\\mp d)/(R\\pm d)^{n-1}$). "
        "It is the form used by Gross and Wilson in the proof of their Proposition 2.8."),
    source=("D. Gilbarg and N. S. Trudinger, Elliptic Partial Differential Equations of Second Order, Problem 2.6, p. 29 "
            "(as cited in Gross–Wilson, Large complex structure limits of K3 surfaces, arXiv:math/0008018v3, proof of Proposition 2.8)"),
    tags=TAGS))
pre, fs = parts("Theorems/Thm_GrossWilsonK3_gibbonsHawking.lean", "gibbonsHawking")
probs.append(dict(
    theorem_name="GrossWilsonK3.gibbonsHawking",
    theorem_title="Gibbons–Hawking coordinates for an $S^1$-invariant Ricci-flat metric in canonical form",
    formal_statement=fs, preamble=pre,
    natural_language_statement=(
        "Let $B$ be the open disc of radius $R$ and let $\\tau$ be holomorphic on $B$ with $\\operatorname{Im}\\tau>0$. "
        "Let $(W,b)$ be an $S^1$-invariant Ricci-flat metric in canonical form on $X=(\\mathbb{C}\\times B)/(\\mathbb{Z}+\\tau(y)\\mathbb{Z})$, "
        "with Kähler form $\\tfrac{i}{2}\\big(W(dx+b\\,dy)\\wedge\\overline{(dx+b\\,dy)}+W^{-1}dy\\wedge d\\bar y\\big)$, "
        "and suppose every fibre has the same volume $\\epsilon=\\int_{X_y}W\\,dx_1\\wedge dx_2$.\n\n"
        "Then there are a real function $u$ on $\\mathbb{C}\\times B$ (the moment map of the $S^1$-action, "
        "$du=-W\\,dx_2+\\operatorname{Re}(iWb\\,dy)$) and a function $V$ on $B\\times\\mathbb{R}\\subset\\mathbb{R}^3$, "
        "in coordinates $(y_1,y_2,u)$, such that:\n\n"
        "1. $V$ is harmonic and positive on $B\\times\\mathbb{R}$;\n"
        "2. $V(y,s+\\epsilon)=V(y,s)$;\n"
        "3. $V(y,u(x,y))=W(x,y)^{-1}$;\n"
        "4. $\\int_0^\\epsilon V(y,s)\\,ds=\\operatorname{Im}\\tau(y)$, the area of the fibre.\n\n"
        "This is the converse direction of the Gibbons–Hawking Ansatz in Gross–Wilson §2: harmonicity of $V=W^{-1}$ "
        "in $(y_1,y_2,u)$ is equivalent to the closedness equations $\\partial_yW=\\partial_x(Wb)$ and "
        "$\\partial_y(W\\bar b)=\\partial_x(W^{-1}+W|b|^2)$."),
    source=("M. Gross and P. M. H. Wilson, Large complex structure limits of K3 surfaces, J. Differential Geom. 55 (2000), "
            "arXiv:math/0008018v3, §2: the converse construction following Construction 2.6, equations (2.5)–(2.7), "
            "and the discussion of S^1-invariant Ricci-flat metrics on elliptic fibrations before Remark 2.7"),
    tags=TAGS))
s, b = api("POST", "/submit-problem", {"problems": probs})
print(s, json.dumps(b)[:1500])
