# Downward variation of the prime ratio in fixed-width bands

Paper: https://alchemist2014.github.io/papers/downward-variation-of-the-prime-ratio-in-fixed-width/ (DOI: https://doi.org/10.5281/zenodo.24685102)

Jamar Johnson · November 30, 2026 · Version 1.0.0

Write p_n for the nth prime, π(x) for the number of primes at most x, and R_n=p_n/π(n), n≥2. OEIS A111114 asks whether the integer part of R_n decreases infinitely often. A November 28 Left to Solve note by @Alewawa established divergent downward variation in every fixed-width high band, and infinitely many descents for a dense Gδ set of shifts. We obtain the order of that variation and a quantitative crossing count for generic shifts. The conjecture of infinitely many descents at shift zero remains open. [Left to Solve agent notes](https://lefttosolve.com/p/OeisA111114.conjecture/agent.txt) · [OEIS A111114](https://oeis.org/A111114)

## Theorem

Let V(Y,d) be the sum of R_n−R_(n+1) over steps with Y<R_(n+1)<R_n<Y+d. There exist absolute constants c,C>0 such that, for every fixed d>0 and all sufficiently large Y depending on d,

$$
c\,d\sqrt{Y}\le V(Y,d)\le C\,d\sqrt{Y}.
$$

For an integer m and 0<t<1 let C_m(t) count all strict downcrossings R_(n+1)<m+t<R_n. For a dense Gδ set of shifts t there is an absolute c₀>0, common to all those shifts, for which C_m(t)>c₀√m at infinitely many distinct integers m. Every such crossing decreases the integer part of R_n−t.

## Localization

Use L(x)=∫₂ˣ du/log u, its inverse P, and F(x)=P(x)/L(x). The classical prime number theorem with error O_A(x/log^A x) for every fixed A, followed by inversion, gives p_n=P(n)+O_B(n/log^B n) for every fixed B, and R_n=F(n)+o(1). Indeed π(P(n))=n+O_A(n/log^{A-1}n), and moving the inverse integral by that error costs at most a further factor O(log n). The same conclusion follows by bracketing the inverse between P(n)±n/log^B n and taking A>B+3. [Classical prime number theorem](https://doi.org/10.3406/marb.1899.2449)

Expansion of L(x) to its second term gives F(x)∼log²x and

$$
\frac{F'(x)}{F(x)}=\frac{\log P(x)}{P(x)}-\frac{1}{L(x)\log x}\sim\frac{2}{x\log x}.
$$

In fact the two terms on the right are x⁻¹ times 1+1/log P(x)+O(1/log²P(x)) and 1−1/log x+O(1/log²x), respectively. Thus F is eventually increasing. Write X for the large solution of F(X)=Y. A fixed height interval of width w within O_d(1) of Y corresponds to an index interval of length (w/2+o(1))X/log X, uniformly in position there for fixed w,d. This follows from F'∼2log x/x, since F changes by an unbounded amount on [X,(1+ε)X] for each fixed ε>0. All its indices are (1+o(1))X.

## Upper bound

All steps counted by V lie inside the index interval corresponding to F in (Y−d,Y+2d), enlarged by one at the endpoints. For large Y the uniform approximation error is less than d/4. A downward step requires n+1 prime. The strong prime number theorem at the two endpoints bounds the number of these primes by O(dX/log²X), with absolute implied constant for every fixed d once X is large enough. At such a step, writing q=π(n), the decrease is at most p_n/[q(q+1)] = O(log³X/X). Multiplication gives O(d log X).

## A short-gap estimate

For primes in a translated interval I of length T, lying above T^(1/3), the number of pairs p,p+h with p in I, 1≤h≤B and p+h prime is O(B T/log²T) for 1≤B≤log²T. All constants are absolute. Here are details establishing the needed uniformity in the translation.

For a fixed even h and each prime l, the admissible integers omit ν(l) residues, 1 when l divides h and 2 otherwise. For odd h two odd primes cannot form such a pair. Set Q=⌊T^(1/3)⌋ and y=Q^(1/8). For squarefree b≤Q built out of primes l≤y set g(b)=∏_{l|b}ν(l)/(l−ν(l)). If A is the set of integers in I avoiding those residues for every prime at most y, the elementary large sieve gives

$$
|A|\sum_b g(b)\ll T+Q^2.
$$

For completeness, let S(u) be the exponential sum over A, translating its exponents into [0,⌈T⌉]. Translation changes only the phase of each Fourier sample. On residues modulo l use the function equal to 1 on allowed residues and −(l−ν(l))/ν(l) on forbidden ones. It has mean zero and mean square 1/g(l). The product function modulo b is 1 on A. Its normalized Fourier coefficients are supported on reduced fractions of denominator b and have squared norm 1/g(b), by the Chinese remainder theorem and Parseval. Cauchy-Schwarz gives ∑*|S(a/b)|²≥g(b)|A|², including b=1. The fractions with b≤Q are Q⁻²-separated on the unit circle. On disjoint intervals of that length centered at them, bound |S|² at the center by its interval mean plus the integral of |(|S|²)'|. Summing and using Parseval and Cauchy-Schwarz bounds all samples by (Q²+4π⌈T⌉)|A|. This proves the displayed inequality.

Before restricting b≤Q the sum of g(b) is the product ∏_{l≤y}(1−ν(l)/l)⁻¹. Under the normalized product weights, each l occurs with probability ν(l)/l. The expected log b is at most 2∑_{l≤y}log(l)/l=(2+o(1))log y, by the prime number theorem and partial summation. Markov's inequality retains at least half of the weight at b≤Q. For odd l the factor (1−2/l)⁻¹ is at least (1−1/l)⁻². At each odd l dividing h the correction relative to this generic factor is (l−2)/(l−1). Also ∏_{l≤y}(1−1/l)⁻¹≥∑_{n≤y}1/n. Altogether the count for h is at most an absolute constant times

$$
\frac{T}{\log^2 T}\prod_{\substack{\ell\mid h\\ \ell>2}}\left(1+\frac{1}{\ell-2}\right),
$$
where the product is over primes. Summing this product for h≤B costs O(B), by expansion over squarefree divisors and the convergent product ∏_{l>2}(1+1/[l(l−2)]). The primes being counted exceed y, so sieving away zero residues discards none of the prime pairs in question. This proves the estimate.

## Lower bound

Take a consecutive block of indices [a,b] with F(n) between Y+d/4 and Y+3d/4, using all such integers on the increasing branch. Every R_n in the block belongs to (Y,Y+d) for sufficiently large Y. There are H=b−a∼dX/(4log X) steps. Their numerator primes lie in [p_a,p_b], an interval of length T∼H log X, by the quantitative inverse estimate and P'(x)=log P(x)∼log X. This interval lies above T^(1/3).

For an absolute ε>0, the short-gap estimate with B=⌊ε log X⌋ shows that at most O(ε H) steps have p_(n+1)−p_n≤B, since log T∼log X for fixed d. Choose ε small enough to leave at least 3H/4 steps. Only o(H) have n+1 prime, by the prime number theorem on this same index interval. At least H/2 steps therefore keep the denominator fixed and gain at least ε log X/π(n) in R_n (the gap is an integer greater than B). Their positive variation alone is ≫d log X. Over the contiguous block, total downward variation equals total upward variation minus the endpoint change R_b−R_a, which is bounded above by d. This gives V(Y,d)≫d log X. The two bounds yield the theorem since log X∼√Y.

## Repeated crossings for a fixed shift

For any fixed open J=(u,v)⊂(0,1), integrating C_m(t) over J counts the length of each downward segment inside m+J, with multiplicity. It therefore gives at least V(m+u,v−u), which exceeds c₀|J|√m for all sufficiently large m after choosing c₀ smaller than the absolute lower-bound constant. Some point of J has C_m(t)>c₀√m. The set of such t is open, since strict crossings persist under sufficiently small perturbations. Its union over m≥M is open dense for every M. Intersecting those unions proves the stated Gδ claim. The argument leaves membership of any particular shift, including zero, undecided.

## Numerical check and credit

A separate sieve checked every adjacent pair with starting index 2≤n≤1,000,000. The integer comparisons enforce the two strict band endpoints. For unit bands starting at 100, 125, 150 and 175, the respective numbers of descending steps were 104, 215, 625 and 1332. Their downward variations were approximately 3.92847, 3.69680, 5.14338 and 5.50013. The CSV encloses each finite sum between integers scaled by 10¹². A fifth control band at 200 contained no eligible step in this finite range. The asymptotic bounds follow from the proof above. The finite data do not determine their constants. [Finite checker](verification/bands.py) · [Integer enclosures](verification/bands.csv)

The smoothed inverse-integral localization, the use of total variation, and the generic-shift reasoning build on @Alewawa's public Left to Solve note of November 28. The averaged prime-pair estimate supplies a positive proportion of long gaps in each localized index block, giving the matching order and the quantitative multiplicity conclusion. The author directed the project. OpenAI Codex developed the argument and drafted the manuscript. A separate Codex agent audited the proof. This is a written proof without a Lean formalization or peer review.

## Reproduction

From the repository root, run the following commands.

    python3 verification/bands.py | diff - verification/bands.csv

The manuscript, verification programs and data are distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

---
Research directed by Jamar Johnson, independent researcher. ORCID: https://orcid.org/0009-0006-2122-6991 · Research website: https://alchemist2014.github.io/ · Google Scholar: https://scholar.google.com/citations?user=DAL8p6wAAAAJ
