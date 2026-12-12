# Algebraic-Geometry Zero-NOT Boolean Circuits, Explicit `(U, V, W)` Bilinear Decompositions, and Bristol Fashion Netlists for NIST Binary ECC Fields (`GF(2^163)`, `GF(2^233)`, `GF(2^283)`), `GF(2^192)`, and `GF(2^256)` at `AD = 1`

Six verified, zero-NOT, zero-XNOR, zero-dead-gate straight-line Boolean circuits over `{AND, XOR}` (`circuits/*.slp`) — paired with five plain-text explicit `(U, V, W)` rank-$r$ bilinear tensor factorizations (`tensors/*.txt`) and five native **Bristol Fashion** circuits (`bristol/*.bristol`, compatible with `MP-SPDZ`, `SCALE-MAMBA`, and `emp-toolkit`) — instantiating **Chudnovsky–Chudnovsky algebraic-geometry interpolation** on the **genus-12 Hermitian quotient $Q_{12}: z^4 + z^2 + z = x^9$** (over $\mathbb{F}_2$ and $\mathbb{F}_4$) and the **genus-28 Hermitian curve $H_8: y^8 + y = x^9$** (over $\mathbb{F}_2$) at `AND`-depth `AD = 1`.

Every `AD = 1` multiplier — independently across its `.slp` circuit, plain-text `(U, V, W)` tensor, and Bristol Fashion `.bristol` netlist — is **algebraically proven exact over all $2^{2m}$ input pairs** (up to all $2^{566}$ input pairs for `GF(2^283)`).

## Headline Results (`AD = 1`, Improving All Three NIST Binary ECC Benchmarks in Ballet–Bonnecaze–Tukumuli 2016 / Ballet et al. 2021, Table 3)

- **`GF(2^163)` (NIST FIPS 186-4 B-163 / K-163, $x^{163} + x^7 + x^6 + x^3 + 1$) at `846` AND gates (`AD = 1`, `34,619` total gates, `GD = 26`):**
  - Constructed on the **genus-12 Hermitian quotient $Q_{12}: z^4 + z^2 + z = x^9$ over $\mathbb{F}_2$** ($\mathcal{L}(174 P_\infty)$, $\dim \mathcal{L}(2G) = 337$, exact `337/337` evaluation rank), combining `41` degree-6 places ($\mathbb{F}_{64}$, `15` ANDs each), `6` degree-5 places (`13` ANDs), `3` degree-8 places (`24` ANDs), `3` degree-4 places (`9` ANDs), `2` degree-3 places (`6` ANDs), `1` degree-2 place at order 3 ($\mathbb{F}_4[t]/(t^3)$, `15` ANDs), and the `3` rational points $(0,0)$, $(1,1)$, $P_\infty$ at orders `(6, 4, 3)` (`14 + 8 + 5 = 27` ANDs via $T_2(6) = 14$, $T_2(4) = 8$, $T_2(3) = 5$): $41 \times 15 + 6 \times 13 + 3 \times 24 + 3 \times 9 + 2 \times 6 + 15 + 14 + 8 + 5 = 846$ AND gates, establishing $\mu_2(163) \le 846$ (`5.190` AND/bit).
  - Improves the elliptic Chudnovsky upper bound $\mu_2^{\mathrm{sym}}(163) \le 906$ of Ballet–Bonnecaze–Tukumuli (2016) / Ballet et al. (2021, Table 3) by **`-60` AND gates (`-6.6%`)** and reduces AND count by **`31.41x`** vs schoolbook (`26,569` ANDs).
  - Paired with `gf2163_inv_min_and` (**`7,614` ANDs**, `AD = 9`, `311,689` total, `GD = 226`) via the optimal 9-multiplication Itoh–Tsujii addition chain (`1, 2, 4, 5, 10, 20, 40, 80, 81, 162`) with Frobenius-fused evaluation.
- **`GF(2^233)` (NIST FIPS 186-4 B-233 / K-233, $x^{233} + x^{74} + 1$) at `1,217` AND gates (`AD = 1`, `66,576` total gates, `GD = 26`):**
  - Constructed on the **genus-28 Hermitian curve $H_8: y^8 + y = x^9$ over $\mathbb{F}_2$** ($\mathcal{L}(260 P_\infty)$, $\dim \mathcal{L}(2G) = 493$, exact `493/493` rank), using `77` degree-6 places (`15` ANDs each), `2` degree-5 places (`13` ANDs), `2` degree-3 places (`6` ANDs), `3` degree-2 places (`3` ANDs), and the `3` rational points $(0,0)$, $(0,1)$, $P_\infty$ at order 3 (`5` ANDs each): $77 \times 15 + 2 \times 13 + 2 \times 6 + 3 \times 3 + 3 \times 5 = 1,217$ AND gates, establishing $\mu_2(233) \le 1,217$ (`5.223` AND/bit).
  - Improves the published bound $\mu_2^{\mathrm{sym}}(233) \le 1,340$ (Ballet–Bonnecaze–Tukumuli 2016; Ballet et al. 2021, Table 3) by **`-123` AND gates (`-9.2%`)** (`44.61x` fewer ANDs than schoolbook `54,289`).
- **`GF(2^283)` (NIST FIPS 186-4 B-283 / K-283, $x^{283} + x^{12} + x^7 + x^5 + 1$) at `1,491` AND gates (`AD = 1`, `94,190` total gates, `GD = 26`):**
  - Constructed on $H_8: y^8 + y = x^9$ over $\mathbb{F}_2$ ($\mathcal{L}(310 P_\infty)$, $\dim \mathcal{L}(2G) = 593$, exact `593/593` rank), using all `83` degree-6 places (`15` ANDs), all `6` degree-5 places (`13` ANDs), `3` degree-8 places (`24` ANDs), all `3` degree-2 places at order 3 (`15` ANDs each), `2` degree-3 places (`6` ANDs), and the `3` rational points at orders `(6, 6, 5)` (`14 + 14 + 11 = 39` ANDs): $83 \times 15 + 6 \times 13 + 3 \times 24 + 3 \times 15 + 2 \times 6 + 14 + 14 + 11 = 1,491$ AND gates, establishing $\mu_2(283) \le 1,491$ (`5.269` AND/bit).
  - Improves the published bound $\mu_2^{\mathrm{sym}}(283) \le 1,668$ (Ballet–Bonnecaze–Tukumuli 2016; Ballet et al. 2021, Table 3) by **`-177` AND gates (`-10.6%`)** (`53.71x` fewer ANDs than schoolbook `80,089`).
- **`GF(2^192)` ($x^{192} + x^7 + x^2 + x + 1$) at `999` AND gates (`AD = 1`, `47,191` total gates, `GD = 26`):**
  - Constructed on **$Q_{12}: z^4 + z^2 + z = x^9$ over $\mathbb{F}_4$** with explicit shifted non-special divisor $G = 102 P_\infty + D_5$ ($\dim \mathcal{L}(G) = 96$, $\dim \mathcal{L}(2G) = 203$, exact `203/203` rank over $\mathbb{F}_4$), using **pure order-1 evaluations** across all `5` $\mathbb{F}_4$-rational points (`3` ANDs each), all `6` degree-2 places (`9` ANDs each), and `62` degree-3 places (`15` ANDs each): $5 \times 3 + 6 \times 9 + 62 \times 15 = 999$ AND gates ($\mu_2(192) \le 999$, `5.203` AND/bit — below 1,000 ANDs, `36.90x` fewer than schoolbook `36,864`).
- **`GF(2^256)` ($x^{256} + x^{10} + x^5 + x^2 + 1$) at `1,320` AND gates (`AD = 1`, `75,599` total gates, `GD = 27`):**
  - Constructed on **$Q_{12}: z^4 + z^2 + z = x^9$ over $\mathbb{F}_4$** with explicit shifted non-special divisor $G = 134 P_\infty + D_5$ ($\dim \mathcal{L}(G) = 128$, $\dim \mathcal{L}(2G) = 267$, exact `267/267` rank over $\mathbb{F}_4$), using `4` affine $\mathbb{F}_4$-rational points (`3` ANDs each), $P_\infty$ at order 2 ($\mathbb{F}_4[s]/(s^2)$, `9` ANDs), `6` degree-2 places (`9` ANDs each), and `83` degree-3 places (`15` ANDs each): $4 \times 3 + 9 + 6 \times 9 + 83 \times 15 = 1,320$ AND gates ($\mu_2(256) \le 1,320$, `5.156` AND/bit).
  - Improves our prior $H_8$ release (`doi:10.5281/zenodo.25113543`, `1,340` AND / `79,237` total) on both metrics: **`-20` AND gates (`-1.5%`)** and **`-3,638` total gates (`-4.6%`)** (`4.97x` fewer ANDs than 8-level Karatsuba `6,561`, `49.65x` fewer than schoolbook `65,536`).

## Complete Circuit, Tensor, and Bristol Fashion Table

All metrics below are computed directly from `circuits/index.json` (`0` NOT gates, `0` XNOR gates, and `0` dead gates in every circuit):

| Circuit | I/O Bits | `#AND` | `AD` | Total Gates | `GD` | Prior Ref `#AND` | `(U, V, W)` Tensor | Bristol Fashion | Verification |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| `gf2163_mul_min_and` | `326 -> 163` | **`846`** | **`1`** | `34,619` | `26` | `906` (`-6.6%`) | `tensors/gf2163_mul_r846.txt` | `bristol/gf2163_mul_a846_g34619.bristol` | EXACT PROOF (all $2^{326}$ pairs) |
| `gf2163_inv_min_and` | `163 -> 163` | **`7,614`** | **`9`** | `311,689` | `226` | — | — | — | 1,030 vecs (`0->0`, boundaries, `x*inv(x)==1`) |
| `gf2192_mul_min_and` | `384 -> 192` | **`999`** | **`1`** | `47,191` | `26` | — | `tensors/gf2192_mul_r999.txt` | `bristol/gf2192_mul_a999_g47191.bristol` | EXACT PROOF (all $2^{384}$ pairs) |
| `gf2233_mul_min_and` | `466 -> 233` | **`1,217`** | **`1`** | `66,576` | `26` | `1,340` (`-9.2%`) | `tensors/gf2233_mul_r1217.txt` | `bristol/gf2233_mul_a1217_g66576.bristol` | EXACT PROOF (all $2^{466}$ pairs) |
| `gf2256_mul_min_and` | `512 -> 256` | **`1,320`** | **`1`** | `75,599` | `27` | `1,340` (`-1.5%`) | `tensors/gf2256_mul_r1320.txt` | `bristol/gf2256_mul_a1320_g75599.bristol` | EXACT PROOF (all $2^{512}$ pairs) |
| `gf2283_mul_min_and` | `566 -> 283` | **`1,491`** | **`1`** | `94,190` | `26` | `1,668` (`-10.6%`) | `tensors/gf2283_mul_r1491.txt` | `bristol/gf2283_mul_a1491_g94190.bristol` | EXACT PROOF (all $2^{566}$ pairs) |

> **Total-gate vs. `#AND / AD = 1` trade-off note:** In Free-XOR MPC, garbled circuits, and leveled FHE, `#AND` and `AD` govern communication and multiplicative noise (`846`–`1,491` ANDs at `AD = 1`). When total gate count (`AND + XOR`) is the sole optimization metric (rather than `#AND` at `AD = 1`), recursive Karatsuba / Bernstein–Chou-style constructions achieve smaller XOR counts at the expense of substantially higher `#AND`.

## Plain-Text `(U, V, W)` Tensor Format (5-Line Verification)

Every file in `tensors/` lists `r` rank-1 bilinear terms `u_k v_k w_k` as fixed-width hexadecimal bitmasks (LSB-first) satisfying:

$$a \cdot b = \bigoplus_{k=1}^{r} \big(\langle u_k, a \rangle_2 \land \langle v_k, b \rangle_2\big) \cdot w_k$$

```python
triples = [tuple(int(x, 16) for x in ln.split()) for ln in open("tensors/gf2163_mul_r846.txt") if not ln.startswith("#")]
def ag_mul(a, b):
    res = 0
    for u, v, w in triples:
        if ((a & u).bit_count() & 1) and ((b & v).bit_count() & 1): res ^= w
    return res
```

## Native Bristol Fashion Format (`bristol/*.bristol`)

Every `AD = 1` multiplier is also exported in standard **Bristol Fashion** format (header `<num_gates> <num_wires>`, `2 <m> <m>`, `1 <m>`, gates `2 1 <in1> <in2> <out> <AND|XOR>`, with output wires strictly at `(num_wires - m) .. (num_wires - 1)`), ready for direct loading into `MP-SPDZ`, `SCALE-MAMBA`, and `emp-toolkit`, and verified identically over all $m^2$ standard-basis pairs by `verify_nist_binary_ecc.py`.

## Exact Algebraic Proof Over All $2^{2m}$ Input Pairs (up to $2^{566}$)

Because every `AD = 1` multiplier uses strictly `AND` and `XOR` gates with every `AND` multiplying one $a$-only linear wire by one $b$-only linear wire, every output bit is structurally guaranteed to compute a pure bilinear form $B_k(a, b)$ over $\mathbb{F}_2$. A bilinear form over $\mathbb{F}_2^m \times \mathbb{F}_2^m$ is uniquely determined by its $m^2$ standard-basis evaluations $(e_i, e_j)$ (`26,569`, `36,864`, `54,289`, `65,536`, and `80,089` pairs respectively). Checking both structural bilinearity and all $m^2$ basis pairs in `verify_nist_binary_ecc.py` — independently for the `.slp` circuits, the `(U, V, W)` `.txt` tensors, and the `.bristol` files — constitutes an **exact mathematical proof over all $2^{326}$, $2^{384}$, $2^{466}$, $2^{512}$, and $2^{566}$ input pairs**.

For `gf2163_inv_min_and`, `verify_nist_binary_ecc.py` verifies `1,030` vectors (`0 -> 0`, `1 -> 1`, boundary vectors, and `1,024` random nonzero elements verifying $x \cdot x^{-1} = 1$; vector-tested, not exhaustively proven) plus negative mutation controls on every artifact.

## Attribution and Prior Art

The theoretical Chudnovsky–Chudnovsky algebraic-geometry interpolation framework and its generalizations to higher-degree places, ramified (derivative) evaluations, and non-special divisors are established by Chudnovsky & Chudnovsky (1988), Shokrollahi (1992), Ballet (1999), Ballet & Rolland (2004), Cenk & Özbudak (2010), Randriambololona (2012), Cascudo, Cramer & Xing (2014), Rambaud (2014), Pieltant & Randriambololona (2015), Ballet, Bonnecaze & Tukumuli (2016, establishing the elliptic Chudnovsky bounds $\mu_2^{\mathrm{sym}}(163) \le 906$, $\mu_2^{\mathrm{sym}}(233) \le 1,340$, $\mu_2^{\mathrm{sym}}(283) \le 1,668$), and surveyed in Ballet, Chaumine, Pieltant, Rambaud, Randriambololona & Rolland (*Russian Math. Surveys* 76(1):29–89, 2021, `arXiv:1906.07456`, Tables 2–3). Small-field bilinear bounds ($\mu_2(2) = 3$, $\mu_2(3) = 6$, $\mu_2(4) = 9$, $\mu_2(5) \le 13$, $\mu_2(6) \le 15$, $\mu_2(8) \le 24$) and truncated short-product bounds ($T_2(3) = 5$, $T_2(4) = 8$, $T_2(5) = 11$, $T_2(6) = 14$) are classical (Winograd 1977; Bărbulescu, Detrey, Estibals & Zimmermann, WAIFI 2012). This release contributes explicit constructions on the genus-12 Hermitian quotient $Q_{12}: z^4 + z^2 + z = x^9$ (including explicit shifted non-special divisors $G = k P_\infty + D_5$ over $\mathbb{F}_4$) and on $H_8: y^8 + y = x^9$, explicit plain-text `(U, V, W)` factor matrices, Paar CSE (1997) `{AND, XOR}` netlists, native Bristol Fashion exports, and the optimal 9-multiplication Itoh–Tsujii (1988) `GF(2^163)` inverter.

## Verification

```bash
python3 verify_nist_binary_ecc.py
sha256sum -c SHA256SUMS
```

## References

- S. Winograd, *Some Bilinear Forms Whose Multiplicative Complexity Depends on the Field of Constants*, Mathematical Systems Theory 10(1):169–180, 1977.
- D. V. Chudnovsky and G. V. Chudnovsky, *Algebraic Complexities and Algebraic Curves over Finite Fields*, Journal of Complexity 4(4):285–316, 1988.
- M. A. Shokrollahi, *Optimal Algorithms for Multiplication in Certain Finite Fields Using Elliptic Curves*, SIAM Journal on Computing 21(6):1193–1198, 1992.
- S. Ballet, *Curves with Many Points and Multiplication Complexity in Any Extension of $\mathbb{F}_q$*, Finite Fields and Their Applications 5(4):364–377, 1999.
- S. Ballet and R. Rolland, *Multiplication Algorithm in a Finite Field and Tensor Rank of the Multiplication*, Journal of Algebra 272(1):173–185, 2004.
- M. Cenk and F. Özbudak, *On Multiplication in Finite Fields*, Journal of Complexity 26(2):172–186, 2010.
- H. Randriambololona, *Bilinear Complexity of Algebras and the Chudnovsky–Chudnovsky Interpolation Method*, Journal of Complexity 28(4):489–517, 2012.
- R. Bărbulescu, J. Detrey, N. Estibals, and P. Zimmermann, *Finding Optimal Formulae for Bilinear Maps*, WAIFI 2012 / IACR ePrint 2012/110.
- I. Cascudo, R. Cramer, and C. Xing, *Torsion Limits and Riemann–Roch Systems for Function Fields and Applications*, IEEE Trans. Inf. Theory 60(7):3871–3888, 2014.
- M. Rambaud, *Multiplication Formulae in Finite Fields via Algebraic Curves*, WAIFI 2014, LNCS 9061.
- J. Pieltant and H. Randriambololona, *New Uniform and Asymptotic Upper Bounds on the Tensor Rank of Multiplication in Extensions of Finite Fields*, Mathematics of Computation 84(294):2023–2045, 2015.
- S. Ballet, A. Bonnecaze, and M. Tukumuli, *On the Construction of Elliptic Chudnovsky-Type Algorithms for Multiplication in Large Extensions of Finite Fields*, Journal of Algebra and Its Applications 15(1):1650012, 2016.
- S. Ballet, J. Chaumine, J. Pieltant, M. Rambaud, H. Randriambololona, and R. Rolland, *On the Tensor Rank of Multiplication in Finite Extensions of Finite Fields and Related Issues in Algebraic Geometry*, Russian Mathematical Surveys 76(1):29–89, 2021 (`arXiv:1906.07456`).
- N. P. Smart et al., *Circuits of Basic Functions Suitable for MPC and FHE* (Bristol Fashion format), COSIC / KU Leuven (`https://nigelsmart.github.io/MPC-Circuits/`).
- T. Itoh and S. Tsujii, *A Fast Algorithm for Computing Multiplicative Inverses in $\mathrm{GF}(2^m)$ Using Normal Bases*, Information and Computation 78(3):171–177, 1988.
- C. Paar, *Optimized Arithmetic for Reed–Solomon Encoders*, IEEE ISIT 1997.
- NIST, *Digital Signature Standard (DSS)*, FIPS PUB 186-4, 2013 (NIST Binary Curves B-163/K-163, B-233/K-233, B-283/K-283).
- VerifyHash, *Algebraic-Geometry Zero-NOT Boolean Circuits and Explicit `(U, V, W)` Bilinear Decompositions for `GF(2^16)`, `GF(2^32)`, `GF(2^64)`, AES-GCM `GHASH` / RFC 8452 `POLYVAL` (`GF(2^128)`), and `GF(2^256)` at `AD = 1`*, `doi:10.5281/zenodo.25113543`, 2026.

## License

MIT License (see `LICENSE`).
