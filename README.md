# The Decidability, Computational Complexity, and Complete Verification of Sigmoid Neural Networks

**Yuxiang Zhao · Tianqi Zhao · Ting Gan**

[Read the preprint](Sigmoid-Verification.pdf) · [LaTeX source](main.tex) · [BibTeX](citation.bib) · [Exact arithmetic examples](checks/identities.py)

**Can a competing label ever outscore the correct label?** Suppose the two scores tie at just one input. Everywhere else the correct label wins. An upper bound on the competitor's advantage can fall from $10^{-6}$ to $10^{-30}$ and still leave this question open.

We study rational feedforward sigmoid networks on compact rational boxes. A single exact tie connects three questions. What arithmetic can a safety verifier decide? How can it certify its answer? How much does the decision cost?

## Decidability

[**Main Theorem 12 · Section 8**](sections/zero.tex) proves that the following four problems are equivalent with respect to decidability.

1. Decide safety for sigmoid networks of arbitrary depth.
2. Decide safety for networks with two hidden layers and input skips, under the promise that the output Hessian satisfies $\nabla^2 f(x)\preceq -I$ throughout the box.
3. Test whether a given exponential polynomial vanishes at a certified regular root of a square system of exponential polynomials.
4. Decide the full first-order theory of the real exponential field $\mathbb R_{\exp}$.

Strong concavity gives a unique maximizer. Yet a single instance in this restricted class can encode the equality test in item 3. Regular sampling and a result on the existential theory of real exponentiation then connect that test to item 4. The equivalence uses **no Schanuel assumption** and makes no polynomial-time claim.

## Complete verification

[Algorithm 1](sections/algorithm.tex) returns a **rational counterexample** or a **finite polynomial proof of safety**. Both answers can be checked over real closed fields. The example below shows why relating different gates can settle a tie that survives every finite stage of separate refinement.

### A tie at an irrational input

Consider a network with one input $x$ in $[0,1]$. Its output is the difference $F(x)=w-r$ between two sigmoid gates. We want to prove that $w$ never exceeds $r$.

![The true output touches zero at log 2. At that input, separate third-order bounds on r and w admit a false violation above the diagonal. A joint cut excludes that entire region.](assets/threshold-tie.svg)

At $x=\log 2$, both final gates receive exactly the same input, so $w=r$. If we bound each gate separately, we can raise $w$ a little while leaving $r$ fixed. The resulting false violation survives **any finite collection of the single-gate Taylor cuts studied here**. Increasing the order still leaves room for a smaller false violation.

A joint cut directly compares the two gates. In this example, **four polynomial inequalities prove safety on the entire interval**, without having to find or represent the irrational maximizing input.

<details>
<summary><strong>See the four inequalities at work</strong></summary>

Let $\sigma(t)=e^t/(1+e^t)$ and write $\mathrm{odds}(y)=y/(1-y)$. The four gates and the intermediate affine expression $H$ are

$$
\begin{aligned}
p&=\sigma(x), &q&=\sigma(2x), &H&=4-36p+25q,\\
r&=\sigma(1), &w&=\sigma(1+H/128).
\end{aligned}
$$

Set $z=\mathrm{odds}(p)$. The first cut gives $z\ge 1+x\ge 1$. Two opposite cuts give $\mathrm{odds}(q)\ge z^2$ and $\mathrm{odds}(q)\le z^2$. Substitution exposes a square.

$$
H=4-\frac{36z}{1+z}+\frac{25z^2}{1+z^2}
=-\frac{(z-2)^2(7z-1)}{(1+z)(1+z^2)}\le 0.
$$

The fourth cut compares the final gates.

$$
r(1-w)\ge (1-r)w(1-H/128)\ge (1-r)w.
$$

Cancelling the common term gives $r\ge w$. All denominators cleared in this proof are positive. All four cuts use just the first-order bound $e^s\ge 1+s$.

The right panel of the figure fixes $H=0$. Applying third-order Taylor lower bounds at $1$ and $-1$ separately to each gate gives the square $[8/11,3/4]^2$. The fourth cut excludes its entire upper triangle.

[Worked example in Section 2.1](sections/problem.tex)

</details>

### Why the verifier terminates

The [finite-exclusion proof](sections/finite.tex) uses the real Schanuel inequality to show that some finite set of joint cuts suffices. Conversely, completeness of this proof system even for two hidden layers **without skips** implies the real Schanuel inequality ([Theorem 9](sections/converse.tex)). This characterizes a particular verifier. Main Theorem 12 allows arbitrary decision procedures.

[Theorem 11](sections/degree.tex) gives a family on which a cut must have exponential degree in the original coordinates. Introducing auxiliary variables can keep individual constraints quadratic. How hard is the decision itself if a verifier is free to choose its proof method?

## Computational complexity

Let $M$ be the largest network output after subtracting the threshold. Safety means $M\le 0$. Strict reachability means $M>0$. Weak and equality reachability ask whether any input gives a nonnegative or zero output, respectively.

| Architecture or hypothesis | Strict reachability | Weak and equality reachability | Safety |
| --- | --- | --- | --- |
| [One hidden layer without skips](sections/shallow.tex) | $\exists\mathbb R$-complete | $\exists\mathbb R$-complete | $\mathrm{co}$-$\exists\mathbb R$-complete |
| Each fixed depth of two or more, and unrestricted depth | $\exists\mathbb R$-hard | $\exists\mathbb R$-hard | $\mathrm{co}$-$\exists\mathbb R$-hard |
| **Assuming Conjecture 1**, arbitrary depth | $\exists\mathbb R$-complete | No additional upper bound from this argument | $\mathrm{co}$-$\exists\mathbb R$-complete |

[Theorems 16–17](sections/affine.tex) and [Theorem 18](sections/gap.tex) reduce the quantitative question to affine inequalities in a vector and its coordinatewise exponential. For a list of rational affine forms of binary length $N$, write

$$
H(A)=\max_{z\in[0,1]^m}\min_i A_i(z,e^z).
$$

**Conjecture 1 asks whether one effective polynomial $p$ works for all instances.**

$$
H(A)>0\quad\Longrightarrow\quad H(A)\ge 2^{-2^{p(N)}}.
$$

If the bound holds, [Algorithm 2](sections/gap.tex) uses one polynomial-size existential real formula for strict reachability, including instances whose maximum is zero. [Theorem 20](sections/gap.tex) proves a converse for this particular test. A general complexity classification does not follow from decidability alone.

[Section 12](sections/rank.tex) proves a separate upper bound for a single exponential equation, using [Appendix I](appendices/oneexp.tex). A gate-to-gate matrix of rank $r$ requires at most $r+2$ exponential equations in our encoding. The extension to several independent equations in Theorem 23 explicitly assumes compact separation.

## Build and check

This repository contains a theory preprint, pseudocode and small reproducible arithmetic checks. The checks exercise identities in the paper on exact rational inputs. They do not verify the general theorems or implement the full verifier.

From the repository root, with TeX Live, latexmk, BibTeX, Python 3 and make installed, run

```sh
make
```

The paper target refreshes [Sigmoid-Verification.pdf](Sigmoid-Verification.pdf). To build just the paper, run `make paper`. To run the examples without TeX, run `python3 checks/identities.py`.

For Overleaf, select [main.tex](main.tex) and pdfLaTeX. The [sections](sections/) and [appendices](appendices/) directories contain the argument and proofs. The network diagram is drawn directly in [TikZ](assets/network.tex). The preprint uses the standard article class. The source bibliography is [references.bib](references.bib).

## Authors and citation

| Author | Affiliation | Contact |
| --- | --- | --- |
| Yuxiang Zhao | School of Computer Science, Wuhan University, Wuhan, China | [yuxiangzhao@whu.edu.cn](mailto:yuxiangzhao@whu.edu.cn) |
| Tianqi Zhao | Zhongguancun Laboratory, Beijing, China | [zhaotq@zgclab.edu.cn](mailto:zhaotq@zgclab.edu.cn) |
| Ting Gan | School of Computer Science, Wuhan University, Wuhan, China | [ganting@whu.edu.cn](mailto:ganting@whu.edu.cn) |

```bibtex
@misc{zhao2026sigmoid,
  author = {Zhao, Yuxiang and Zhao, Tianqi and Gan, Ting},
  title = {The Decidability, Computational Complexity, and Complete Verification of Sigmoid Neural Networks},
  year = {2026},
  month = dec,
  note = {Preprint}
}
```
