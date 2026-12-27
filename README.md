# Exact Verification of Sigmoid Networks at Zero Margin

**Yuxiang Zhao, Tianqi Zhao, and Ting Gan**

[**Read the paper (PDF)**](paper.pdf) · [LaTeX source](main.tex) · [Four-gate example](problem.tex) · [Verification algorithm](algorithm.tex) · [Build instructions](#build-the-paper)

Can a classifier ever give a competing label a higher score than the designated label? Let $f(x)$ be the competitor's advantage. Safety means $M=\max_{x\in X} f(x)\le 0$. If the labels tie at just one input, then $M=0$. Even arbitrarily narrow bounds that straddle zero leave the question open.

The paper studies logistic sigmoid networks with rational parameters, a scalar affine readout and a compact box $X$ with rational endpoints. It gives a verification procedure that searches for either a rational input with $f(x)>0$ or a finite collection of polynomial inequalities that rules out every violation.

## Main results

**One hidden layer suffices for $\exists\mathbb{R}$-completeness.** For a network whose readout uses only the hidden layer, the procedure always terminates. Each of the three questions “Does some input satisfy $f(x)>0$, $f(x)\ge 0$, or $f(x)=0$?” is individually $\exists\mathbb{R}$-complete. Safety is complete for the complementary class. For an instance of bit length $N$, a safe network admits at most $2^{O(N)}$ cuts of degree at most $2^{O(N)}$. An unsafe network can require $2^{\Theta(N)}$ bits even for its shortest explicit rational counterexample. [Theorem 1](shallow.tex)

**Two hidden layers capture strict reachability at arbitrary depth.** A polynomial-time construction turns any ordinary layered network $f$ into a two-hidden-layer network $G$ with no skip connections. For each original input $x$,

$$
f(x)>0 \quad\Longleftrightarrow\quad \exists z\; G(x,z)>0.
$$

Here $z$ ranges over a bounded auxiliary box. Dropping those auxiliary coordinates recovers exactly the original set of violating inputs. The reduction concerns strict violations. [Theorem 4](depth.tex) · [Construction](compiler.tex)

**The completeness of this proof rule has an arithmetic characterization.** The paper shows that the following statements are equivalent.

- The real Schanuel inequality holds.
- Every zero-margin instance admits a finite safety certificate using these cuts.
- Algorithm 1 terminates on every input.

Requiring termination just for ordinary networks with two hidden layers already gives the same equivalence. This characterization concerns the specific proof rule above. Every answer the procedure returns is sound independently of the inequality. [Theorems 2–3](finite.tex) · [Theorem 5](converse.tex)

**Some certificates need exponential degree.** For each $n\ge 3$, the paper constructs a two-hidden-layer network with input skips and $3n+1$ gates. Its maximum is zero at a unique interior point. The smallest possible maximum cut degree in a safety certificate is exactly $2^n$. [Theorem 6](cost.tex)

## Why combine gates?

For a gate $y_i=\sigma(t_i)$, its odds satisfy $y_i/(1-y_i)=e^{t_i}$. Combining gates with integer coefficients $a_i$ gives

$$
\prod_i \left(\frac{y_i}{1-y_i}\right)^{a_i}
= \exp\left(\sum_i a_i t_i\right).
$$

An odd-order Taylor lower bound on the exponential gives a polynomial inequality after clearing positive denominators. When the weighted sum vanishes, the bounds for $a$ and $-a$ force an exact identity between gate outputs.

In the [four-gate example](problem.tex), the network touches zero only at $x=\log 2$ on $[0,1]$. Every finite collection of single-gate cuts still admits a spurious violation. Four first-order cuts suffice once gates can be combined. In particular, the preactivations $x$ and $2x$ force the second gate's odds to equal the square of the first gate's odds. The certificate never needs to specify the irrational maximizer.

## Manuscript status

This repository contains the manuscript and LaTeX sources of a theoretical draft. The [closing section](closing.tex) records the draft's review status and AI disclosure.

## Build the paper

Open [main.tex](main.tex) in Overleaf with pdfLaTeX, or run the following command in the repository root.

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

The paper uses AMS math, PSNFSS, booktabs, TikZ and hyperref. All figures are drawn in LaTeX. The bundled LNCS class and bibliography style are covered by the [Springer license](Springer-license.md).

## Further reading

- [Introduction](intro.tex) and [related work](related.tex)
- [Exact ties](sign.tex), [precision bounds](precision.tex) and [fixed directions](fixed.tex)
- [Auxiliary proofs](proofs.tex) and [sum-of-squares proof degree](sos.tex)
