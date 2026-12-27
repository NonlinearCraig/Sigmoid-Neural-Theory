# Exact Verification of Sigmoid Networks at Zero Margin

[**Read the paper (PDF, 34 pages)**](paper.pdf) · [LaTeX source](main.tex) · [Main results](#main-results) · [Build instructions](#build-the-paper)

**Yuxiang Zhao¹ · Tianqi Zhao² · Ting Gan¹**

¹ School of Computer Science, Wuhan University, Wuhan, China — [yuxiangzhao@whu.edu.cn](mailto:yuxiangzhao@whu.edu.cn), [ganting@whu.edu.cn](mailto:ganting@whu.edu.cn)<br>
² Zhongguancun Laboratory, Beijing, China — [zhaotq@zgclab.edu.cn](mailto:zhaotq@zgclab.edu.cn)

Can a verifier prove that a sigmoid network never exceeds a threshold when it **attains the threshold exactly**? Write $f(x)$ for the output minus the threshold and $M=\max_{x\in X} f(x)$. Safety means $M\le 0$. At $M=0$, a sequence of intervals straddling zero can converge to the right answer without ever proving it.

We give a procedure that searches for a rational violating input or a finite safety proof. **The procedure always terminates for one hidden layer with no input skip to the readout.** Two hidden layers already capture strict reachability at arbitrary depth. Even for two layers without skips, completeness of the polynomial proof rule is equivalent to the real Schanuel inequality.

## Main results

We study logistic sigmoid networks with rational parameters and a scalar affine readout on compact boxes with rational endpoints. Depth counts hidden layers. Unless stated otherwise, each layer reads only its predecessor and the readout uses only the final hidden layer. $N$ is the binary input size.

| Question | Result | Where to look |
| --- | --- | --- |
| How hard is reachability with one hidden layer? | Existence of an input satisfying $f(x)>0$, $f(x)\ge 0$ or $f(x)=0$ is, in each case, $\exists\mathbb R$-complete. Safety is $\mathrm{co}$-$\exists\mathbb R$-complete. | [Theorem 1, p. 6](shallow.tex) |
| How small can a nonzero margin be? | With one layer, the minimum nonzero absolute margin for size at most $N$ is $2^{-2^{\Theta(N)}}$. A shortest explicit rational violation can require $2^{\Theta(N)}$ bits. | [§3.4, p. 8](shallow.tex) · [Proposition 2, p. 24](fixed.tex) |
| What survives a reduction to two layers? | A polynomial-time construction preserves the entire set of strict violations under projection, hence also safety. | [Theorem 4, p. 11](depth.tex) |
| When do finite cuts suffice at every tie? | Exactly when the real Schanuel inequality holds. The converse already holds for two layers without skips. | [Theorems 2–3, pp. 9–11](finite.tex) · [Theorem 5, p. 13](converse.tex) |
| How costly can a safety proof be? | One family forces a cut of degree $2^n$. A separate family gives a sharp degree bound for direct sum-of-squares proofs. | [Theorem 6, p. 16](cost.tex) · [Theorem 7, p. 32](sos.tex) |

## Four cuts prove safety. Six certify an exact tie.

In the [four-gate example](problem.tex) on $[0,1]$, the network reaches zero only at $x=\log 2$. Every finite set of single-gate Taylor cuts leaves a spurious positive output, even if the first two gates are constrained exactly. The missing information is how gates vary together.

For a gate $y_i=\sigma(t_i)$, its odds are $u_i=y_i/(1-y_i)=e^{t_i}$. For an integer direction $a$ and odd Taylor order $h$, we use

$$
\prod_i u_i^{a_i} = \exp(a^\top t)
\;\ge\; T_h(a^\top t), \qquad T_h(s)=\sum_{j=0}^{h}\frac{s^j}{j!}.
$$

Clearing positive denominators gives a polynomial inequality in the original gate variables. When $a^\top t=0$, the cuts for $a$ and $-a$ force an exact product identity. In the example, the preactivations $x$ and $2x$ force $u_2=u_1^2$. Four first-order cuts prove $M\le 0$. Two more, together with stationarity and endpoint conditions, prove $M=0$ without evaluating the network at the irrational maximizer.

[Algorithm 1](algorithm.tex) checks rational samples and adds cuts violated by candidate solutions of the polynomial relaxation. A safety certificate consists of the cuts and a proof that the relaxed violation query is empty. The general procedure also allows skip connections. **Every answer is sound, and the algorithm terminates at any depth whenever $M\ne 0$.** The [three-way test](sign.tex) distinguishes $M<0$, $M=0$ and $M>0$. It terminates unconditionally for one ordinary hidden layer and under the real Schanuel inequality in general.

<details>
<summary>How many cuts must be evaluated at one candidate?</summary>

For $m$ gates and direction radius $k$, [Proposition 1, p. 21](sign.tex) bounds the number of cut evaluations in one separation call by

$$
2(4m+1)^m\bigl(1+\lceil\log_2 k\rceil\bigr).
$$

The test groups directions by scale and sign, then selects representatives for the current candidate. The bound counts evaluations involving powers. Selecting representatives can still require visiting every integer direction in the search region.

</details>

## Short formulas and long counterexamples at one layer

Without an input skip to the readout, a small **common scaling** of all preactivations preserves strict, weak and equality reachability. Even for equality, the witnessing input may change while the answer stays the same.

- **Decision.** A [polynomial-size existential formula](precision.tex) confines the exponential base to the stable interval using arithmetic–geometric means. A [reduction from quartic positivity](shallow.tex) gives matching hardness.
- **Certification.** One can compute a fixed list of joint directions before refinement. All multigate cuts can use Taylor order one. Only single-gate orders need to increase. Every safe instance admits a certificate with at most $2^{O(N)}$ cuts of degree at most $2^{O(N)}$. These bounds cover the cuts alone.

A [five-gate family on one input](shallow.tex) attains both worst-case scales in the table. Even **a fixed finite set of rational parameters** allows the following examples, each with $O(n)$ gates and $O(n)$ nonzero connections.

| Family | Positive maximum | Minimum denominator bits for one coordinate |
| --- | --- | --- |
| [One layer, hidden fan-in at most three](fixed.tex) | $2^{-\Theta(2^n)}$ | $\Theta(2^n)$ bits |
| [Two layers, Appendix D.5](compiler.tex) | Below $2^{-3^n}$ | At least $3^n$ bits |

Here $n$ indexes each family. The last column minimizes over all rational violations for a designated coordinate. The bounds concern explicit fractions.

## What the two-layer reduction preserves

[Theorem 4](depth.tex) constructs one ordinary two-hidden-layer network $G$ in polynomial time. For every original input $x$,

$$
f(x)>0 \quad\Longleftrightarrow\quad
\exists(t,s)\in[-R,R]^m\times[0,2^{-20}]\quad G(x,t,s)>0.
$$

If the first layer has width $n_1$ and the source has $m$ further gates, the new widths are at most $n_1+3m+4$ and $26m+7$. The auxiliary inputs guess later preactivations and a scale. Inconsistent guesses incur a penalty. At $s=0$ the output is always zero, so even strictly safe sources become zero-margin instances. This explains why the reduction covers strict reachability and safety but does not preserve weak or equality reachability.

**Open problem.** Does $M>0$ imply $M\ge 2^{-2^{p(N)}}$ for some fixed polynomial $p$ at depth two? [Appendix D.4, p. 27](compiler.tex) proves that this bound at two layers is equivalent to such a bound at arbitrary layered depth. A positive answer would establish $\exists\mathbb R$-completeness of strict reachability at arbitrary layered depth. Bounding the directions and orders needed for a two-layer zero-margin proof also remains open.

## Why completeness is an arithmetic question

The real Schanuel inequality says that for any $\mathbb Q$-linearly independent real tuple $t_1,\ldots,t_\ell$,

$$
\operatorname{trdeg}_{\mathbb Q}\mathbb Q(t_1,\ldots,t_\ell,e^{t_1},\ldots,e^{t_\ell})\ge\ell.
$$

[Theorem 5](converse.tex) and [Proposition 3](proofs.tex) connect this inequality to four equivalent statements.

1. **Finite exclusion.** A rational semialgebraic set disjoint from the relevant sigmoid graph can be excluded by finitely many cuts if its closure is compact and all gate values in the closure lie strictly between zero and one. The set itself may approach the graph arbitrarily closely.
2. **Zero-margin certificates.** Every network with $M=0$ admits a finite safety proof using these cuts.
3. **Termination.** Algorithm 1 halts on every input. Requiring this only for ordinary two-hidden-layer networks gives the same equivalence.
4. **Bounded universal statements.** In the theory $T_2$, the exponential is an order-preserving isomorphism from addition to positive multiplication and satisfies every odd Taylor lower bound. This theory proves every true universal sentence over closed bounded rational boxes, including formulas with nested exponentials.

The [forward proof](finite.tex) covers all points of contact by finitely many integer relations. The [converse](converse.tex) transfers perturbations through the depth reduction. It still holds when the verifier adds stationarity and one-sided derivative tests. Its scope is this proof rule, with no necessity claim for other decision procedures.

## Two different costs of a proof

**How large must a single cut be?** A cut has total degree $\lVert a\rVert_1+h$ before eliminating variables. For each $n\ge 3$, [Theorem 6](cost.tex) constructs a two-layer network with input skips, $3n+1$ gates and a unique nondegenerate interior maximum of zero. Every finite certificate must use a direction whose first $n$ coordinates are a nonzero integer multiple of $(1,2,4,\ldots,2^{n-1})$. Raising the Taylor order cannot compensate for a fixed cap on the number of gates per cut. The optimal maximum degree in the original variables is exactly $2^n$. Allowing additional inequalities based on the log-odds function gives the same example a quadratic certificate of polynomial bit length.

**How hard is it to combine low-degree inequalities?** [Theorem 7](sos.tex) studies a separate one-layer family with $2n+6$ gates, odd $n\ge3$, penalty $\delta\ge0$ and maximum $-\varepsilon$ for $0\le\varepsilon\le1/2$. For $\delta+\varepsilon>0$, the minimum degree of a direct sum-of-squares representation in the specified quadratic module modulo a Boolean equality is

$$
\Theta\!\left(n+(\delta+\sqrt{\varepsilon})^{-1/2}\right).
$$

At $\delta=\varepsilon=0$ the network is safe, yet no such representation exists. Allowing products of different generators removes the obstruction.

## Build the paper

Open [main.tex](main.tex) in Overleaf with pdfLaTeX, or run the following command from the repository root.

~~~sh
latexmk -pdf main.tex
~~~

For a manual build, run pdfLaTeX, BibTeX and two further pdfLaTeX passes.

~~~sh
pdflatex -halt-on-error main.tex
bibtex main
pdflatex -halt-on-error main.tex
pdflatex -halt-on-error main.tex
~~~

The build produces `main.pdf`. The [repository PDF](paper.pdf) is a copy of that output. The paper uses AMS math, PSNFSS, booktabs, TikZ and hyperref. The bundled LNCS class and bibliography style are covered by the [Springer license](Springer-license.md).

This is a theoretical draft. See [related work](related.tex) and the [conclusion](closing.tex) for context, open questions, review status and the AI disclosure.
