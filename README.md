# Complete Verification of Sigmoid Networks by Joint Polynomial Cuts

[**Read the preprint (PDF, 34 pages)**](paper.pdf) · [Algorithm 1](algorithm.tex) · [LaTeX source](main.tex) · [BibTeX](citation.bib)

| Author | Affiliation | Email |
| --- | --- | --- |
| Yuxiang Zhao | School of Computer Science, Wuhan University, Wuhan, China | [yuxiangzhao@whu.edu.cn](mailto:yuxiangzhao@whu.edu.cn) |
| Tianqi Zhao | Zhongguancun Laboratory, Beijing, China | [zhaotq@zgclab.edu.cn](mailto:zhaotq@zgclab.edu.cn) |
| Ting Gan | School of Computer Science, Wuhan University, Wuhan, China | [ganting@whu.edu.cn](mailto:ganting@whu.edu.cn) |

We give a **sound, complete, and terminating decision procedure** for exact threshold verification of feedforward sigmoid networks of arbitrary depth. It handles skip connections and **terminates even at zero margin**, when the network attains the threshold exactly. To the best of our knowledge, this is the first algorithm designed specifically for sigmoid networks to provide all three guarantees in this setting.

## What the algorithm decides

The network has rational parameters and a scalar affine readout. Inputs range over a compact real box $X$ with rational endpoints. Subtract the rational threshold from the output to obtain $f(x)$, and let $M=\max_{x\in X}f(x)$.

[Theorem 1, p. 5](algorithm.tex) guarantees that Algorithm 1 always stops with exactly one of two answers.

| Answer | Returned if and only if | Evidence |
| --- | --- | --- |
| **SAFE** | $M\le 0$ | A finite list of joint polynomial cuts that rules out every strict violation. |
| **UNSAFE** | $M>0$ | A rational input $q$ with $f(q)>0$ and a refinement stage $k$ certifying the violation. |

**Each answer can be checked with one polynomial infeasibility test over the reals using rational coefficients.** The checker reconstructs the cuts from the evidence. It never needs to evaluate a sigmoid or replay the search. The extension in [Proposition 2, p. 22](sign.tex) also distinguishes strict safety ($M<0$) from an exact tie ($M=0$).

## Why the search terminates at zero margin

In the [four-gate example, §2.1](problem.tex), the output reaches zero only at $x=\log 2$. Every finite collection of single-gate Taylor cuts still permits a spurious positive output. **Four first-order cuts prove safety. Six cuts plus derivative conditions certify the exact tie.** Neither proof needs to name the irrational maximizer.

The key is to compare several gates at once. For a logistic gate $y_i=\sigma(t_i)$, the odds $u_i=y_i/(1-y_i)$ equal $e^{t_i}$. For an integer vector $a$ and an odd Taylor order $h$, we have

$$
\prod_i u_i^{a_i}=\exp(a^\top t)\ge \sum_{j=0}^{h}\frac{(a^\top t)^j}{j!}.
$$

Clearing positive denominators gives a polynomial cut. Where $a^\top t=0$, the opposite cuts for $a$ and $-a$ force an exact identity. For example, preactivations $x$ and $2x$ give $u_2=u_1^2$.

For $M\ne 0$, uniform convergence of single-gate bounds suffices. At $M=0$, [Theorem 2, p. 7](finite.tex) proves that finitely many joint cuts exclude all remaining spurious violations, even when they approach a true threshold contact arbitrarily closely. This finite exclusion argument uses the real case of [Schanuel’s inequality](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex). The algorithm itself searches over integer directions and odd orders using rational polynomial constraints.

[Proposition 1, p. 21](sign.tex) also bounds the work of finding a violated cut at a candidate. For $m$ gates and direction radius $k$, at most $2(4m+1)^m(1+\lceil\log_2 k\rceil)$ cut evaluations suffice. This count excludes linear comparisons and the cost of selecting representatives.

## Reachability, depth, and precision

Depth counts hidden layers. The following results hold for ordinary layered networks without skips. Strict, weak, and equality reachability ask whether some input satisfies $f(x)>0$, $f(x)\ge 0$, or $f(x)=0$, respectively.

| Architecture | Each of the three reachability problems | Safety |
| --- | --- | --- |
| [One hidden layer, Theorem 3, p. 9](shallow.tex) | $\exists\mathbb{R}$-complete | $\mathrm{co}$-$\exists\mathbb{R}$-complete |
| [Every fixed depth $L\ge 1$ and unrestricted depth, Corollary 1, p. 12](shallow.tex) | $\exists\mathbb{R}$-hard | $\mathrm{co}$-$\exists\mathbb{R}$-hard |

**One hidden layer.** For instances of binary size at most $N$, the smallest nonzero absolute margin is $2^{-2^{\Theta(N)}}$. A shortest explicit rational counterexample can require $2^{\Theta(N)}$ bits. On the safe side, one can fix all joint directions before refinement. First-order multigate cuts suffice alongside higher-order single-gate bounds. Both the number and the maximum degree of the cuts can be bounded by $2^{O(N)}$. [Proof and precision bounds](precision.tex)

**Two hidden layers.** [Theorem 4, p. 12](depth.tex) reduces strict reachability at arbitrary layered depth to two hidden layers in polynomial time. For every original input $x$,

$$
f(x)>0 \quad\Longleftrightarrow\quad \exists z\in Z\;\; G(x,z)>0,
$$

where $Z$ is a bounded auxiliary box. Projecting away $z$ recovers the entire set of violating inputs. The construction can map a strictly safe network to one with maximum zero, so the same reduction does not preserve weak or equality reachability.

[Corollary 2, p. 14](depth.tex) reduces an open question to two layers. Does some fixed polynomial $p$ guarantee $M\ge 2^{-2^{p(N)}}$ whenever $M>0$? Such a bound holds at arbitrary layered depth if and only if it holds at depth two.

## What finite certificates can prove

Let $\mathsf{T}_2$ denote the theory of ordered exponential fields with odd Taylor lower bounds.

- **For one specification**, [Theorem 5, p. 14](converse.tex) shows that Algorithm 1 returns a safety certificate exactly when $\mathsf{T}_2$ proves the safety formula. Finite lists of two-sided Taylor remainder bounds have the same proving power. This equivalence is independent of Schanuel’s inequality.
- **Across all specifications**, [Theorem 6, p. 15](converse.tex) proves that the real Schanuel inequality, finite exclusion, certification at every tie, termination on every input, and completeness of $\mathsf{T}_2$ for bounded universal sentences are equivalent. [Two hidden layers without skips](transport.tex) already suffice for the converse, even with derivative conditions at maximizers.
- **For a fixed number of exponentials**, [Corollary 3, p. 16](converse.tex) preserves the equivalence between the arithmetic inequality, finite exclusion, and bounded universal completeness when the tuple length, number of graph equations, and number of distinct exponential terms are each limited to $r$. The bounded universal result permits nested exponentials and addresses the bounded case of [Kovalyov’s Question 5.3](https://arxiv.org/abs/2612.01938).

## How large must a cut be?

[Theorem 7, p. 17](degree.tex) gives a two-hidden-layer family with skips and $3n+1$ gates. For every $n\ge 3$, each certificate using the original cuts must include a direction whose first $n$ entries are a nonzero integer multiple of $(1,2,4,\ldots,2^{n-1})$. Increasing the Taylor order alone cannot make up for a fixed limit on how many gates a cut may involve.

The optimal maximum cut degree in the original variables is **exactly $2^n$**. With two additional rules for log-odds and paired gates, the same networks admit **quadratic certificates of polynomial bit size**. [Matching upper and lower bounds](cost.tex)

## Build and cite

This repository contains the theoretical paper and its proofs. [Algorithm 1](algorithm.tex) is pseudocode. The build needs no solver or dataset.

Open [main.tex](main.tex) in Overleaf with pdfLaTeX, or run the following command from the repository root with TeX Live and BibTeX installed.

~~~sh
latexmk -pdf -halt-on-error main.tex
~~~

The build produces **main.pdf**. The supplied preprint is [paper.pdf](paper.pdf). The diagram is drawn in TikZ. See the [Springer license](Springer-license.md) for the bundled LNCS class and bibliography style.

[Download the BibTeX entry](citation.bib) · [Comparison with Verisig](related.tex) · [Open questions and AI disclosure](closing.tex)
