# Novelty and priority check for the 59a lower bound

## Refresh, 18 Dec 2026 (finished about 04:25 UTC)

| Where | What was checked | Result |
| --- | --- | --- |
| Constant page, upstream `main` at `965c866` (17 Dec 2026, 17:02 UTC) | `constants/59a.md` read in full; README row 59; top of `progress.md` | best lower bound `0.302825260034*` [NW2026-59b] (degree 14, r = 5202498353/2^34, merged as `01cd983`); before it [NW2026-59a] 0.302825198405*, [Kaw2026-59a] 7471/24671, [Du2026-59a] 2101/6938, [Kir2026], [AF2026]. Upper record `0.302825279490987594821834194063173855725667276911722753225751*` [Tir2026-59a]. README cell `0.3024 (0.302825260034*)`. The page's summary range still shows [NW2026-59a]'s `0.302825198405*`; the patch updates it |
| Upstream pull request heads | all 1081 heads fetched (refs up to #1117); every head that is not an ancestor of `main` and changes `constants/59a.md` was diffed against its merge base; heads from #900 on were also searched for any added line mentioning 59a, Bohr or bidisc | 7 unmerged heads change the page (#154, #295, #403, #413, #417, #503, #528, all from Aug to 4 Dec, all superseded by merged entries); their largest added lower entry is 0.3024 (#403) or 0.302824532254 (#417). No head from #900 on adds a 59a entry. The key `[GuptaC59a2026]` is used nowhere |
| D. Wright's repository `d3lefts/d3lefts` (source of [NW2026-59a], [NW2026-59b]) | full commit log, HEAD `54aaf50` (17 Dec, 20:19 local) | no 59a work after `80b7e53` (the [NW2026-59b] archive). No degree-16 certificate is public |
| arXiv API | `all:bidisc AND all:Bohr`, newest first | no entries |
| Zenodo API | `"bidisc" Bohr`, newest first | nothing on the bidisc Bohr radius (top hits unrelated, 14 to 16 Dec) |
| Palomar registry API | `q=bidisc`, `q=Bohr` | no bidisc entry (the five Bohr hits are about almost-periodic operators and other topics) |
| Conjectures.io | `/problems` and `/results` pages | no mention of Bohr or bidisc |

Conclusion of the refresh: on 18 Dec 2026 the certificate still beats every lower bound on the page and in
every pull request head, by 1.80e-8 over [NW2026-59b]. The gain is now in the eighth decimal.

Risk, higher than on 15 Dec: [NW2026-59b] reached degree 14 two days after [Kaw2026-59a] reached degree
12. The degree-16 ceiling of the method is 0.3028252787, 7e-10 above this bound, so a degree-16 run by
anyone else could overtake it by a hair, and a degree-18 run would clearly beat it. Re-check the page and
the open pull requests on the day of the pull request.

## First check, 15 Dec 2026 (superseded for the page and pull requests, kept for the record)

Checked 15 Dec 2026 (UTC): by the sources referee (R3, `independent/referees/R3-sources.md`) earlier the
same day, and re-checked by me at about 11:55 to 12:05 UTC. Repeat on the day the pull request is opened.

| Where | What was checked | Result |
| --- | --- | --- |
| Constant page, upstream `main` at `f82e729` (15 Dec 2026, 09:04 UTC) | `constants/59a.md` read in full; README row 59; `progress.md` | best lower bound `2101/6938 = 0.302825021620*` [Du2026-59a] (last change to the page: `8e203b2`, 13 Dec); upper record `0.302825279490987594821834...*` [Feng2026g]; README cell `0.3024 (0.302825021620*)`. The page's summary range still shows the older `0.302824532254*` [Kir2026]; the patch updates it |
| Upstream pull request heads | all 820 heads up to #856 (open and closed; the REST API for the repository answers 403 from here, so all heads were compared directly). R3 fetched them; I listed them again with `git ls-remote` and every head SHA is unchanged | `constants/59a.md` has 22 versions across the heads; the largest lower-table entry in any of them is `2101/6938` [Du2026-59a]. A search of every head for 59a values between 0.302825 and the upper record (README, `progress.md`, `MAINTENANCE.md`, `certificates/`) finds only Du's 2101/6938 and the upper bounds. The key `[GuptaC59a2026]` is used nowhere |
| G. Du's repository `math-optimization-problems/c59a-bidisc-bohr` | HEAD by `git ls-remote` | `4826357` (15 Dec 00:50 UTC), the same commit R3 read: a documentation change, still degree 12 and 2101/6938. No degree-14 or degree-16 result is public |
| W. Kirschenman's repository `willk30/optimization-certificates` | read by R3 | `c59-bohr-lower` last changed 26 Nov (degree 10) |
| arXiv API | `all:"Bohr radius"`, newest first (and, by R3, bidisc, bidisk, polydisc, Agler, semidefinite) | newest relevant item 2612.13534 (8 Dec 2026, Schur-Agler class), which quotes K_2 >= 0.3006; no SDP or Agler lower bound for K_2 on arXiv |
| Zenodo API (R3, partial: result pages truncated) | "bidisc", "bidisk", "c59a", "Bohr radius" | [AF2026]'s records and older bounds (0.3024, 0.301665); nothing above 2101/6938 |
| Palomar registry API, Conjectures.io (R3, Conjectures.io partial) | bohr, bidisc, agler | no bidisc Bohr entry |
| GitHub repository search (R3) | bohr bidisc, bohr bidisk, c59a, bohr agler, bohr sdp, recent pushes | Jacklinge12 (5 Dec, 0.3028249, degree 11), lluiseriksson (10 Dec, 0.302100), tejasvi (Oct, 0.301665): all weaker. Two exact-value claims, below |

## Two public exact-value claims

- `jiuxun9x/exact-value-of-the-bohr-radius-of-the-bidisc` at `72bf404` (3 Dec 2026): a preprint giving
  K_2 as the root of an explicit one-parameter equation, which would put K_2 at 0.30282527949... The
  README says the conclusions are tentative. The page records only its upper witness [Jiu2026Bidisc].
- `intern233/bidisc-bohr-radius` at `ff81962` (7 Dec 2026): claims a Lean 4 proof of the same exact
  characterization, with K_2 pinned to 62 digits, again 0.30282527949... Not on the page, in no pull
  request head and not in the Palomar registry.

Both heads are unchanged today (`git ls-remote`). If either claim is correct, a lower bound above r0 is
already public. Neither has been accepted on the page as a lower bound, neither was checked here, and this
certificate does not rely on either. The README, PR body and STATEMENT.md therefore say "best lower bound
recorded on the page or in any open pull request", not "best known".

Conclusion: within the sources that could be reached on 15 Dec 2026, no certified lower bound for K_2
above 2101/6938 is recorded on the page or in any pull request head, and no SDP or certificate-style lower
bound above 2101/6938 was found anywhere.

Method priority: none claimed. The relaxation and the matrix-cube certificate are those of [AF2026],
[Kir2026] and [Du2026-59a]. What is new is the degree (16), the sparse form of the cube blocks
(Lemma 4 of PROOF.md) and the certificate itself.

Risk: the method has a ceiling at each degree (0.3028252787 at degree 16, 0.3028252794 at degree 18), and
[Du2026-59a]'s author has the same pipeline at degree 12. A degree-18 certificate would beat this bound,
and anyone with the method can produce one within days. A timestamped public deposit (repository commit or
Zenodo record) should be made before or together with the pull request.

Not checked: comment threads of upstream pull requests and issues (the REST API is not reachable from
here); GitHub code search (needs sign-in); the correctness of the two exact-value claims.
