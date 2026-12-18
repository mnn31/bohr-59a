# R3: sources and novelty referee for 59a candidate K_2 >= 151412639/500000000

Referee R3 (sources and novelty), 15 Dec 2026. I read only `CANDIDATE/` (STATEMENT.md, PROOF.md, README.md,
SHA256SUMS, the JSON header fields), the page `constants/59a.md`, and sources I fetched myself. I did not read
lane notes or code, the judge's notes, or the R1/R2/independent verifier files. I ran no downloaded code. Every
clone below is read-only data in its own directory under the scratchpad.

## Verdict: PASS WITH CHANGES

The claim matches the page's definition exactly: the same normalisation, and the lower-bound side. The cited
theorems are stated correctly as used. On the page and in every fetched PR head, the bound is new. Two editorial
changes are needed, plus one honest-disclosure change:

1. **Disclose two public exact-value claims (required).** Two public, unrefereed claims predate the candidate. If
   correct, each implies a lower bound above r0, but neither is on the page or in any PR head (details in the
   NOVELTY section). STATEMENT.md should say: "best lower bound **recorded on the page or in any open PR**".
   It should also name intern233/bidisc-bohr-radius (7 Dec) and jiuxun9x (3 Dec) as unrefereed exact-value claims
   that this certificate does not rely on and does not confirm.
2. **Agler citation (minor).** Agler 1990 (OT 48) proves the Herglotz representation for operator-theoretic
   (Agler-class) functions. That this class contains every Schur function on D^2 is Andô's inequality. PROOF.md
   should name Andô explicitly (T. Andô, Acta Sci. Math. (Szeged) 24 (1963), 88-90), or cite the textbook
   chapter: Agler-McCarthy GSM 44, Ch. 11 (the bidisk), which uses the Andô dilation of Ch. 10. PROOF.md already
   points to the textbook "via Andô's inequality", so this is wording, not a gap.
3. **Typo (minor).** In PROOF.md Section 1, "Re(1 - f) > 1 - |f| > 0" should read "Re(1 - f) >= 1 - |f| > 0".
   Equality Re f = |f| can occur. The conclusion Re H > 0 is unaffected.

None of these changes affects the mathematics or the certificate.

## 1. Claim vs the page's definition (VERIFIED)

- The page defines S_d = {analytic f: D^d -> D} (open disc), ||f||_1 = sum |f_alpha|, f_r(z) = f(rz), and
  K_d = sup{r > 0 : ||f_r||_1 <= 1 for all f in S_d}. C_59 = K_2. STATEMENT.md copies this verbatim:
  the same open disc, |alpha| = alpha_1 + alpha_2, and the same sup.
- **Side.** The theorem proves ||f_{r0}||_1 < 1 for every f in S_2. Hence r0 lies in the set whose sup defines
  K_2, and K_2 >= r0. This is a lower bound, and it goes in the "Known lower bounds" table. The direction is
  correct.
- **Reduction (PROOF.md Section 1).** The coefficient-moduli-preserving rotations are applied correctly. Then
  H = (1-f)/(1-a), a = f(0) in [0,1), and ||f_r||_1 = a + (1-a) sum_{n>=1} r^n ||H_n||_1. This is the same
  Carathéodory-class reduction the page cites ("reduction lemma (Tomar, Lemma 2.1)" in the [AF2026] row). I
  re-derived it and it is correct, apart from the ">" typo in change 3.
- **Exact rationals** (Arb, 300 bits, plus Python Fractions; my own script):
  - r0 > 2101/6938, since 151412639·6938 = 1050500889382 > 1050500000000 = 2101·5·10^8. The gap is 2.5638e-7.
  - r0 is below the page's best upper bound 0.302825279490987594821834... [Feng2026g] by 1.490988e-9. This is
    consistent with every recorded upper bound.
  - B = 576460740430463617/2^59 (2^59 = 576460752303423488 checked), so 1 - B = 2.05963e-8.
  - Independent tail T = 2 sum_{n>=17} sqrt(n) r0^n. I summed the terms to n = 1999 and bounded the remainder by
    the term ratio sqrt(1+1/N) r0. Result: T = [1.8136418151679817e-8 +/- 2.4e-28], matching PROOF.md's three
    values.
  - 1 - B - T = 2.45988406587e-9 > 0, matching the claimed slack 2.459884e-9.
- The certificate header (`k16_r302825278.json`) has format laneC-sparse-v1, K = 16, r = "151412639/500000000",
  and B = "576460740430463617/576460752303423488". This matches the statement. All five SHA-256 sums in
  SHA256SUMS check OK.
- The positive-definiteness of the 302 matrices is **not** checked by me. That is the numerics referees' role.

## 2. Cited theorems (VERIFIED as stated and as used, except where marked)

| item | as used in PROOF.md | source check | status |
|---|---|---|---|
| Agler's theorem on D^2 | For holomorphic g: D^2 -> closed disc, 1 - g(z)conj g(w) = sum_i (1 - z_i conj w_i) <u_i(z), u_i(w)> with holomorphic u_i into Hilbert spaces | Bibliography VERIFIED: zbMATH 0733.32002, "On the representation of certain holomorphic functions defined on a polydisc", Topics in Operator Theory, Hellinger Mem. Vol., OT 48, 47-66 (1990). Knese 2025 (arXiv 2410.21693v3, ref [1]) cites it identically (MR1207393). The zbMATH review shows the paper solves the Herglotz representation problem for functions with Re psi(rT) >= 0 for commuting contractions T. The statement for **all** Schur functions on D^2 therefore needs Andô's inequality as well (see change 2). Knese 0909.1828, eq. (1.3), states exactly this decomposition for any Schur f on D^2, attributing it to Agler. | Correct as used; add Andô |
| Textbook form | Agler-McCarthy, *Pick Interpolation and Hilbert Function Spaces*, GSM 44, AMS 2002, "chapter on the bidisc (Agler's theorem via Andô)" | VERIFIED via zbMATH review and Knese's reference [3] (MR1882259): Ch. 10 covers Andô dilation; Ch. 11 covers Nevanlinna-Pick on the bidisk. No theorem number is cited, and I did not check one (the AMS bookstore returned 403). | Correct |
| Hilbert-space-valued power series on D^2 | Absolutely and locally uniformly convergent expansion, so the coefficients of <v(z), v(w)> form a Gram matrix | Standard (vector-valued Cauchy formula). Not fetched. The page's [AF2026] and [Wei2026b] rows rely on the same step. | Standard; INFERRED, not fetched |
| (2.1) Cayley algebra | H + conj H' = 2(1 - g conj g')/((1-g)(1-conj g')) | Re-derived by hand | VERIFIED |
| (2.2) coefficient identity, Lemma 3 (weak duality) | E = sum_i (G_i - J_i G_i J_i^*), tr(ZE) = -sum tr(D_i(Z) G_i) | Re-derived by hand, including the border bookkeeping Z(u)[m,0] = r^{\|m\|} u_m/2 (needs row 0 of Z_m to be 0) | VERIFIED |
| Lemma 6a (Carathéodory \|c_n\| <= 2) | Proved in full | Proof checked: (1/pi) ∫ Re h = 2 Re h(0) = 2 | VERIFIED |
| Lemma 6b ("Newman-type", \|\|H_n\|\|_1 <= 2 sqrt n) | Proved in full by discrete Parseval at n points after merging the a_0 and a_n terms | Proof checked, including n = 1. The page's [Kir2026] row calls it "Newman's discrete-Parseval tail", and Kirschenman's PROOF.md (pinned repo, read as data) calls it "the classical Newman estimate". The attribution is not load-bearing, because the proof is self-contained. | VERIFIED |
| Page references [AF2026], [Kir2026], [Du2026-59a], [Feng2026g] | Method lineage and record values | All four rows read on the page; the values quoted in STATEMENT.md match | VERIFIED |

## 3. NOVELTY (15 Dec 2026, about 11:50-12:30 UTC)

### 3a. The page and the repository (VERIFIED)
- I ran `git fetch origin main`: origin/main = f82e729e2621 (15 Dec 09:04 UTC). `origin/main:constants/59a.md`
  is byte-identical to the local working copy. Its last change is 8e203b2 (13 Dec), which added [Du2026-59a]
  2101/6938.
  - Lower table maximum: 2101/6938 = 0.302825021620* [Du2026-59a].
  - Upper record: 0.302825279490987594821834194063173855726* [Feng2026g].
  - README row: `0.3024 (0.302825021620*)`.
  - Side note for whoever submits: the page's own summary line 46 still reads "0.302824532254* <= K_2". Du's merge
    did not update it, so a submission should fix that line too.
- **PR heads.** `git fetch --depth 1 origin '+refs/pull/*/head:refs/remotes/pr/*'` gave 820 refs (PRs up to
  #856), both open and closed. This is a superset of the open PRs: the GitHub REST pull list was refused in this
  session (HTTP 403), so I could not filter for open state.
  - 699 refs carry a 59a.md that differs from main, with 21 distinct blobs. All of them are older bases. The
    largest lower-table entry in any of them is 0.302824532254* [Kir2026].
  - A grep of all 820 trees for 59a lower-bound strings (0.30282503-0.30282526, 2101/6938, 0.302825278) outside
    59a.md finds only Du's 2101/6938 (in progress.md, on main-based heads) and maintenance-log text.
  - No PR head mentions intern233, jiuxun9x's lower endpoint, or any 59a lower bound above 2101/6938.

### 3b. External sources

| source | query / URL | read status | finding |
|---|---|---|---|
| arXiv API | https://export.arxiv.org/api/query, search_query "Bohr radius" AND bidisc / bidisk / polydisc / Agler; "Bohr" AND semidefinite; abs:"K_2" AND Bohr (sorted by date) | read | Newest relevant result is 2612.13534 (Allu-Manna-Pal, 8 Dec 2026, "Bohr radius for Schur-Agler class"). I read its PDF: it quotes K_2 >= 0.3006 (Knese) and gives no K_2 bound above that. No arXiv item has an SDP/Agler lower bound for K_2. |
| Zenodo API | https://zenodo.org/api/records?q=... ("bidisc" OR "bidisk" OR "c59a"; "Bohr radius"; bohr bidisc) | curl got 403 (rate limit); read via WebFetch, first ~100k chars of each result page only | Relevant records: 24714222 (Abi-Farah, 0.3024; it mentions degree 10, 0.302824532), 24644752 (0.301665), 24714032 (U(2) certificate, no bound), 25199634 (Iordanis archive, which mentions only "C_59a UB"), 25164705 (one-variable Bohr phase cancellation, no K_2 statement in metadata). **No Zenodo record found with a K_2 lower bound > 2101/6938.** Pages were truncated, so coverage is partial. |
| Conjectures.io | https://conjectures.io, /problems, /results (pages 1-9), /problems?q=bohr | partially read: the HTML lists only 24 of 324 problems and about 15 results, and the rest loads by JS | 0 occurrences of bohr/bidisc/bidisk/polydisc in any fetched HTML. The site lists Lean-stated conjectures, mostly Erdős problems. No 59a entry seen. |
| Palomar registry | https://data.palomar-registry.org/api/v1/results?q=bohr, "bohr radius", bidisc, "bidisk bohr", agler; /recent.json; /repositories/math-optimization-problems/c59a-bidisc-bohr.json | read (JSON API, registry-wide search) | "bohr" hits only four unrelated entries (Bohr sets etc.). Every other query returns 0. Du's repository is not registered (404). **No bidisc Bohr entry.** |
| GitHub repository search | api.github.com/search/repositories: bohr+bidisc, bohr+bidisk, c59a, 59a+bohr, "bohr radius lower", bohr+agler, bohr+sdp, user:dxspacescience, org:math-optimization-problems, bohr radius pushed:>2026-12-08 | read. Code search was not used (it needs authentication); the GitHub per-repo API is blocked here, so I read repos by `git clone` as data. | See the next table. |
| Du's repo | github.com/math-optimization-problems/c59a-bidisc-bohr | cloned, read | HEAD 4826357 (15 Dec 00:50 UTC) is a docs-only refinement. The claim is still 2101/6938 at degree 12. **No degree-14/16 result pushed** as of the fetch. The org has 39 repos, and c59a-bidisc-bohr is its only 59a repo. |
| Kirschenman repo | github.com/willk30/optimization-certificates | cloned, read | c59-bohr-lower was last changed 26 Nov (degree 10). Nothing newer. |
| Web search | several queries (degree 14/16, 0.3028252, conjectures.io, Palomar) | read | Nothing new beyond the above. |

GitHub repos with a 59a claim (read as data, nothing run):

| repo | date | claim | relation to r0 |
|---|---|---|---|
| Jacklinge12/c59-bohr-bidisc-lower-bound | 5 Dec | K_2 >= 0.3028249 (degree 11), "not yet submitted" | weaker than both 2101/6938 and r0 |
| lluiseriksson/bohr-bidisk-coupled-rigidity | 10 Dec | K_2 > 0.302100 | weaker |
| tejasvi(-releases)/bidisc-bohr-radius* | Oct | 0.301665 | weaker |
| **jiuxun9x/exact-value-of-the-bohr-radius-of-the-bidisc** @72bf404 | 3 Dec | Preprint: "an exact characterization" of K_2 as the root of max_t B_r(t) = 1. README: "Using the lower endpoint for K_2 requires the theorem and its separate computational certificate"; "conclusions are tentative". The page records **only its upper witness** [Jiu2026Bidisc]. | If the theorem holds, it implies K_2 > 0.30282527949..., above r0. It is unrefereed, self-described as tentative, and not recorded as a lower bound. |
| **intern233/bidisc-bohr-radius** @ff81962 | 7 Dec | Claims a Lean 4 proof (9,421 modules, 1.18 GB of Lean source, "three standard axioms") of the exact characterization, with A/10^62 < K_2 < (A+2)/10^62, A = 30282527949098759482183419406317385572566727691172275322575077. It also formalizes Kirschenman's degree-10 bound. | If correct, it implies K_2 > 0.302825279490987..., which strictly beats r0. It is **not on the page, in no PR head, and not in Palomar**. I have not verified it, and it has no independent replay that I could find. |

### 3c. Novelty conclusion
- **VERIFIED.** r0 = 0.302825278 exceeds every lower bound recorded on the page (on upstream main at 15 Dec
  09:04 UTC) and every lower bound in all 820 fetched PR heads. It beats the record 2101/6938 [Du2026-59a] by
  2.56e-7. No arXiv, Zenodo (partial), Palomar or Conjectures.io (partial) item, and no GitHub repo found, carries
  an *SDP/certificate-style* lower bound between 2101/6938 and r0 or above r0.
- As of 15 Dec 00:50 UTC, Du's public repo shows no degree-14 result. A later push or PR cannot be excluded.
- **Caveat (INFERRED, must be disclosed).** Two earlier public, unrefereed manuscripts (jiuxun9x, 3 Dec;
  intern233, 7 Dec, with a claimed Lean formalization) assert the exact value K_2 ≈ 0.30282527949098759.... If
  either is correct, a lower bound larger than r0 is already in the public domain. Neither has been accepted onto
  the page as a lower bound. The candidate's novelty claim should therefore be phrased relative to the page and
  PR record (change 1), not as "best known anywhere".

## 4. VERIFIED vs INFERRED

- **VERIFIED by me:**
  - Definition match and side.
  - The exact comparisons with 2101/6938 and with the upper record.
  - B, the independent Arb tail bound, and the slack 2.4599e-9.
  - SHA-256 sums.
  - Re-derivation of PROOF.md Sections 1, 2 (algebra), 3, 5 and 6.
  - Bibliographic data for Agler 1990 (zbMATH 0733.32002, MR1207393) and for GSM 44 (MR1882259).
  - The page state on origin/main.
  - The PR-head scan.
  - The Du, Kirschenman, Jacklinge, Eriksson, jiuxun9x and intern233 repo contents (README level).
  - Palomar and arXiv searches.
- **INFERRED / not checked:**
  - The vector-valued power-series step (standard; not fetched).
  - The exact theorem number in Agler-McCarthy.
  - Open vs closed status of PRs (the API was refused, so I scanned all heads).
  - Zenodo and Conjectures.io coverage is partial (truncation, JS pagination).
  - The correctness of the jiuxun9x and intern233 exact-value claims.
  - The PD checks of the certificate (other referees' role).
