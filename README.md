# No three in line in the integer cube

[中文导读](README.zh-CN.md) · [Construction](construction.md) · [Refinement](refinement.md) · [Comparison](comparison.md) · [Certificate archive](certificates.zip)

**How many lattice points fit inside an $n \times n \times n$ cube if every straight line can contain at most two of them?** Let $M(n)$ denote the maximum. The lines may have any direction and the three points need not be equally spaced.

The construction starts with a surface containing 42 points for $p=7$. Each panel below shows one horizontal slice. A point in one panel can align with points in other panels, so every triple must be tested in three dimensions.

![Seven slices containing six points each for the surface 2xy−xz−yz = 2 modulo 7.](slices.svg)

## How reflection buys extra points

For an odd prime $p$, take $2xy-xz-yz=2c$ over the field of $p$ elements with $-c$ a nonsquare. At each height $z$ the equation becomes

$$
(x-z/2)(y-z/2)=c+z^2/4.
$$

The right side never vanishes. This gives $p-1$ points at each height. A line of varying height would have to factor the irreducible quadratic on the right into two affine factors to lie on the surface. The fixed-height sections contain no lines either. Consequently each finite-field line meets the surface in at most two points.

Now enlarge the box to side about $5p/4$. Some residues have several representatives at the corners of a small array. A collinear triple would force two of its points to have the same residue. Only a short list of directions remains. Reflection identifies the possible second residue in each direction. If several diagonals all conflict with the same point, deleting that point once can free several corners. This shared saving drives the gain.

## Proposed lower bounds

The target is $L=\liminf_{n\to\infty} M(n)/n^2$. Each proposed bound $L\ge C$ gives $M(n)\ge(C-\varepsilon)n^2$ for every fixed $\varepsilon>0$ and all sufficiently large $n$.

| Route | Lower bound for $L$ | Where to check |
| --- | ---: | --- |
| [Rasmussen, cells-v1.0.1](https://github.com/knutimon/no-three-in-line-cubes/releases/tag/cells-v1.0.1) | $113035/104544$ | [Pinned comparison](comparison.md), §1 |
| Short hand proof | $649/600$ | [Construction](construction.md), §§1–4 |
| With an eight-column table | $2599/2400$ | §4, recommended first read |
| Full hand proof | $23423/21600$ | §5, three intersection integrals |
| F07 with finite certificates | $1.0873801887\ldots$ | §§6–12 and both appendices |
| F07 with overlap correction | **$1.0873801956\ldots$** | [Refinement](refinement.md), §7 |

The last step recovers $1/144787500$ by counting an overlap only once. The exact proposed constant is

$$
C_+=\frac{11929365093454005181114111}{10970739710868691353600000}.
$$

The increase of about $0.0061608$ is relative to the specific public version above. Optimality, priority and the existence of a limit remain open here. The [comparison](comparison.md) also derives an application to straight-line drawings of complete graphs, allowing edge crossings.

## Reproduce the checks

Run from this repository with **Python 3.10+**. The last two commands also use **Node.js 20+**. No external packages or network access are needed.

~~~sh
python3 -ISB check.py --quick
python3 -ISB check.py
python3 -ISB check.py --rebuild
~~~

- **Quick** verifies the rational constants, templates, hand tables and overlap tetrahedron.
- **Default** checks the F06 and F07 tables and rational volumes, then tests 96 parameter choices per version. See [§6.1 of the refinement](refinement.md) for a boundary case at $p=379$.
- **Rebuild** additionally reruns both original appendices and compares the regenerated tables and trees after decompression.

[The checker](check.py) verifies the archive digest and the internal manifest before running the original scripts in a temporary directory. [SHA256SUMS](SHA256SUMS) covers the files in this repository. The detailed proofs and verification notes are in Chinese. The computations check finite parts of the argument. The passage to all sufficiently large sides still requires mathematical review.

## Citation and correspondence

Use [CITATION.cff](CITATION.cff) to cite this version. Corrections are welcome via Issues or email. Please include the relevant section, theorem or command and the version you used.

**Qizheng Duan** · [ORCID 0009-0000-9292-3790](https://orcid.org/0009-0000-9292-3790) · [damienduan888@gmail.com](mailto:damienduan888@gmail.com) · [Alternate · 13991239918@163.com](mailto:13991239918@163.com)

GPT-6.3 Astra was used in the research. OpenAI Codex assisted with reference checks, verification runs and release preparation. The manuscripts and internal checks have not undergone external peer review.
