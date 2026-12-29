# Planar Bell locality with four settings versus any finite list

**Partial result for [PC-91359](https://github.com/OpenRSI-Foundation/physics-commons/issues/13201).** If one party uses at most four planar directions and the other any finite number, the correlations $c\cos\alpha_i\cos\beta_j+s\sin\alpha_i\sin\beta_j$ admit a local model for every $c^2+s^2\le1$. All angles are allowed. A counterexample to the full conjecture would need at least five settings on **each** side. This work does not decide that remaining range.

The [proof](proof.md) reduces all relevant Bell tests to CHSH and five explicit norm inequalities. Two follow from [orthogonal pairs and integer box checks](proof_be.md). The other three use a tangent bound at 81 axis ratios with convex interpolation and a separate [analytic proof at extreme ratios](small.md), including [two scalar estimates](scalars.md). The finite checks cover continuous parameter regions.

## Reproduce

Use Python 3.11 with its standard library and a 64-bit C++17 compiler supporting signed 128-bit integers (Clang or GCC). Run in the directory containing this file.

~~~sh
python3.11 -IB enumerate4.py
python3.11 -IB check_be.py
clang++ -O3 -std=c++17 tangent.cpp -o tangent
./tangent > nodes
awk '{a+=$4;c+=$7;d+=$10}END{print NR,a,c,d,a+c+d}' nodes
~~~

Require every command to succeed. The first prints the six split forms and totals 20, 26, 988 and 762. The second reports 75,181 certified boxes in B and 14,049 in E. The C++ program prints one row per node, with the exponent, numerator and three triples of bound, certified leaves and maximum depth. It fails on an unresolved region. The final summary should have 81 rows counted. Our reference leaf counts are 1,533,264, 1,929,402 and 2,207,024 (5,669,690 in total). The split order can vary with the build. The inequalities deciding acceptance use integer arithmetic throughout. These checks complement the written argument. The problem calls for expert review.

## Context and attribution

[Wu, Proposition 2 and the questions on page 16](https://arxiv.org/pdf/2611.24604v2) gives the result through three settings on one side. [Avis, Imai and Ito, Theorem 9](https://arxiv.org/pdf/quant-ph/0605148) discuss four versus four correlation facets. We use a separate reduction for an arbitrary opposite list. [Xiaotian Li's proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/13201) supplies the problem, a separation formulation and a finite-grid example. Our contribution is the four-versus-arbitrary locality bound. We make no priority claim for the facet enumeration itself.

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex and collaborating AI agents selected the problem, developed the arguments, implemented the checks and reviewed the work. No independent human mathematical verification is claimed. See the [work record](log.md), [technical excerpts](trace/steps.json) and [licenses](LICENSE.md).
