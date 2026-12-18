# Statement

**Claim (one line):** K_2 >= 151412639/500000000 = 0.302825278 (Bohr radius of the bidisc, constant 59a), by a degree-16 sparse matrix-cube Agler certificate with Newman tail, exact slack 1 - B - T >= 2.459884e-9.

## Precise mathematical statement

Let D = {z in C : |z| < 1}, and let S_2 be the set of holomorphic f : D^2 -> D. For f(z) = sum_{alpha in N_0^2} f_alpha z^alpha
and r > 0 put ||f_r||_1 = sum_alpha |f_alpha| r^{|alpha|}, where |alpha| = alpha_1 + alpha_2. The page
(constants/59a.md) defines

    K_2 = sup { r > 0 : ||f_r||_1 <= 1 for all f in S_2 }.

**Theorem.** Let r0 = 151412639/500000000. For every f in S_2,

    sum_alpha |f_alpha| r0^{|alpha|} < 1.

Consequently K_2 >= r0 = 0.302825278.

## Comparison with the page (refreshed 18 Dec 2026 against upstream `main` at `965c866`)

* Lower record on the page: 0.302825260034* [NW2026-59b] (17 Dec 2026, degree 14, r = 5202498353/2^34
  = 0.30282526003429666...). r0 - 5202498353/2^34 = 1.7966e-8 > 0 (exact rational comparison), so r0 is
  strictly larger. Earlier lower entries on the page, all smaller: [AF2026] 0.3024, [Kir2026]
  0.302824532254*, [Du2026-59a] 2101/6938 = 0.302825021620*, [Kaw2026-59a] 7471/24671 = 0.302825179360*,
  [NW2026-59a] 0.302825198405*.
* Upper record on the page: 0.30282527949098759482183419406317385572566727... [Tir2026-59a]. r0 lies
  below it by 1.49e-9, so the claim is consistent with all recorded upper bounds. Against [NW2026-59b] the
  new bound closes 92.3% of the remaining gap (1.946e-8 before, 1.49e-9 after).
* This is the best lower bound **recorded on the page or in any open pull request**: every unmerged pull
  request head upstream (refs up to #1117, fetched 18 Dec 2026) that touches 59a was compared; none lists
  a lower bound above 0.302825260034.
* Two earlier public, unrefereed manuscripts claim the exact value of K_2, which would imply a lower
  bound above r0: jiuxun9x/exact-value-of-the-bohr-radius-of-the-bidisc (3 Dec 2026, self-described as
  tentative; the page records only its upper witness [Jiu2026Bidisc]) and intern233/bidisc-bohr-radius
  (7 Dec 2026, with a claimed Lean formalization giving K_2 to 62 digits). Neither is recorded on the
  page as a lower bound. This certificate does not rely on either claim and does not confirm either.
* The comparison in the first version of this bundle (15 Dec 2026, against [Du2026-59a] at `f82e729`)
  is superseded by this one.

## Certificate

* `k16_r302825278.json` (format `laneC-sparse-v1`, 7.8 MB),
  SHA-256 `59ffae2db3024509d2844cfefed79fb56de13fd0dfc115e952d8954bd6f573ef`.
* K = 16, r = 151412639/500000000, B = 576460740430463617/2^59 = 0.99999997940369778...,
  all matrix entries are integers over 2^60.
* Producer: lane C-upside, with its own code (SCS solve, rounding, Clarabel polish). The solver code is
  not needed to check the certificate.
  Proof: `PROOF.md`.
