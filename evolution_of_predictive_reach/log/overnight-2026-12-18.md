# Working plan for the night of 17 to 18 December 2026

Written before the programme owner went offline, so that the work can be
resumed from this file alone. If you are picking this up with no memory of
the conversation, read this file, then `README.md`, then `log/decisions.md`.

## The north star

Can a system held out of equilibrium by a sustained supply of free energy
spontaneously give rise to persistent subsystems that acquire information
about the future of their environment, use it to capture free energy, and go
on acquiring more?

Everything done tonight has to serve that question. The aim is an analytical
theory, not a tuned demonstration. When in doubt between two pieces of work,
do the one that bears on self-reinforcement (why accumulation would continue),
because every source so far agrees that is the open centre.

## What the owner delegated (decision D013)

1. Keep the root question as the fixed point.
2. Iterate on the open questions beneath it.
3. Use judgment on how to apply findings from the literature, the archive and
   earlier models.

Review happens together at broad checkpoints. The next one is the morning
of 18 December.

## Limits I keep while working alone

- The root question does not change. Changes to the programme beneath it are
  allowed, each as a decision in `log/decisions.md` marked "made alone, for
  review", with the record that prompted it.
- Nothing from a superseded programme edition is adopted by copying (rule 9).
- Every result goes through the loop: brief naming what is known, pre-
  registration, report, independent review, assessment. No step is skipped
  to save time.
- All work happens on branches. `main` is only ever merged into after review.
- At most four agents at once, and at most one running simulations (two cores).
- Literature agents fetch only links returned by a search or written in a
  brief, and never wait on an approval prompt.
- No action outside this repository and this session.

## Order of work

### 1. Finish the groundwork (D012)

- [x] Inventory A001 merged, independently verified by A003, and entered in
      the ledgers (D014).
- [x] L002 (closest prior art): merged.
- [x] L003 (Still's results, reference index): merged. K04, K11, K12 corrected.
- [x] Fill `knowledge/`, one file per leaf: all fifteen drafted and merged.
- [ ] Have a separate agent check each leaf file against its sources, after
      A003 has fixed the archive IDs.
- [ ] Write `knowledge/gaps.md`: the open items across all leaves, ranked by how
      much each bears on the root question and how cheaply it can be moved.

### 2. Decide what the gaps imply

- [ ] Resolve proposals N001 to N004, and the seven results and six conflicts
      listed in `legacy/archive-2026-12-17/PROGRAMME-DIFFERENCES.md`.
- [ ] Record any change to the programme as a decision, with its reason.

### 3. Iterate on the top gaps

- [ ] Take the top one or two items from `gaps.md`. For each, decide whether it
      needs a derivation, a model or more reading. Prefer a derivation where
      one is possible.
- [ ] Run each as an iteration through the full loop. Known candidates, to be
      confirmed or displaced by the gap ranking:
      - the function test, using the matched intervention of K12 and the
        repairs the I001 review asked for;
      - whether a sequence of opportunities can arise from a single law of
        motion, building on whatever the archive's prediction-limits package
        established;
      - when holding a record internally beats re-reading it from the
        environment (proposal N003).
- [ ] A finding that looks like a principle is rebuilt in a second,
      independently constructed model before it is called one (rule 6).

### 4. Morning checkpoint

- [ ] Write `log/checkpoint-2026-12-18.md`: what is now known for each part of
      the root question, the gap ranking, the iterations run and their
      verdicts, every decision made alone, what failed, and the questions that
      need the owner's judgment.

## If something goes wrong

- An agent stalls or returns nothing: record it, relaunch once with a narrower
  task, then move on.
- A push fails: retry once, then keep working locally and record it.
- A result contradicts the programme: do not adjust the programme to fit.
  Record the contradiction, send it to an independent reviewer, and put it at
  the top of the checkpoint.
- Nothing left that clearly serves the root question: stop and write the
  checkpoint. Do not invent work.

## Progress notes

Append dated lines below as each item completes. Take the time from the
system clock (`TZ=America/Toronto date`), not from memory.

- 2026-12-17, about 23:25 (Toronto). I001 assessed (supported, narrowed) and merged. Programme
  comparison A002 merged. A001, L002 and L003 running.
- 2026-12-17 23:31 (Toronto). L002 merged. Main points: function has been shown in Gray-Scott spots only with designed memory (Bartlett and Louapre 2022) and in an undesigned multistable network without any information or energy measure (Rivoire and Bunin, now PNAS 2026). Lee, Flack and Krakauer 2024 derive that optimal memory grows as the square root of environmental persistence, and that feedback on the environment lengthens memory when returns are private and shortens it when they are shared. Both nearest models saturate. A001 and L003 still running.
- 2026-12-17 23:34 (Toronto). L003 merged, with its alerts renumbered A7 and C10 to C14. The result that most constrains what comes next is KL01: at one temperature information cannot return more than it costs, so a subsystem that gains by predicting needs two sources of fluctuation, and the model has to name them. Load-bearing literature results are now KL01 to KL06 in `known-results.md`. A001 still running.
- 2026-12-17 23:42 (Toronto). Inventory A001 merged (INVENTORY.md, PROPOSED-LEDGER.md). Its main finding for the programme: no archive model generates a sequence of opportunities from supply and transport alone, and every ladder model assumes heritable agents. Reinvestment removal gave depth 1 only because it also removed the only source of variation; with variation at birth the same ceiling is reached without reinvestment. Launched: A003 (independent verification of the proposed entries, then entry into the ledgers) and three synthesis agents filling `knowledge/` (S1: sections 0 and 1; S2: sections 2 and 3; S3: sections 4, 5 and 6.2).
- 2026-12-17 23:53 (Toronto). S3 merged: leaf files for 4.1, 4.2, 5 and 6.2 drafted. Points to carry: (a) none of the seven citations behind 'measured in living systems' has been read in full, and the square-root relation the programme states for E. coli is not confirmed by any note; (b) P03 fails in an archive model where every simpler class persists, so its conditions need narrowing; (c) no bound replaces K01 for the part of the environment a subsystem alters. Needs-reading lists from all three synthesis agents will go into one literature request (L004) once S1 and S2 return. A003, S1 and S2 still running.
- 2026-12-17 23:56 (Toronto). S2 merged: leaf files for 2.1, 2.2, 3.1, 3.2, 3.3 drafted. For the central problem (section 3): every recorded case of exploitation raising the value of further prediction is loss avoidance; a transport-derived record opens one further step and almost never a second; no model lacks a preset cap; there is no clean reinvestment-removal test. Smallest next questions it proposes: (2.1) reanalyse I001's runs for whether pulses beat passive medium on later substrate at their own location; (2.2) whether a pulse's lifetime depends on the record earlier pulses left, by substituting an independent record; (3.1) derivation: does a spatially transported record lose the sufficiency that caps the well-mixed trace model; (3.3) derivation: let the ceiling Q of K09 depend on a finite-lifetime record and ask whether growth replaces the fixed point and survives a public record. Launching two reading requests from the needs-reading lists: L004 (works bearing on section 3 and function) and L005 (works the programme cites but nobody has read, including the E. coli relation).
- 2026-12-17 23:57 (Toronto). S1 merged: leaf files for 0.1, 0.2, 1.1 to 1.4 drafted. All fifteen leaf files now exist as drafts. From S1: nothing in any source exceeds the existence standard for function; no pair of (bits held, free energy converted) has been measured for any self-organised subsystem; KL01 is unproven for isothermal chemical driving, so what replaces a temperature difference with two chemical reservoirs is an open derivation; the cost of holding a record per unit time is absent from our sources. L004 and L005 launched. Next: when A003 returns, merge it, then have the leaf files checked against sources with final ledger IDs, then write gaps.md.
- 2026-12-17 23:58 (Toronto). A003 merged: 64 archive items checked, 51 verified, 12 corrected, 1 not verified (the trace model cannot serve as a second implementation for P07 or P08, because its consumers deposit by rule). Ledger now has K14 to K34 (with gaps), P09 to P19, X10 to X18. Two things A003 left for assessment: P02 holds a pooled block's mean return at break-even, not each source's; and X04's 'stays at depth one' depends on the measure of depth. Launching two checkers on the leaf files (C1: sections 0 to 2; C2: sections 3 to 6) to replace provisional archive IDs with final ones and check every statement against its source.
- 2026-12-18 00:15 (Toronto). L004 merged. Its main consequence is D015: at one temperature under chemical driving there is no net gain from information (KL07), so 'capturing free energy' in M01 can only mean maintaining the subsystem's own non-equilibrium structure. The derivation proposed in Q1.2 already exists in the literature (alert A8) for well-mixed, labelled-state systems; what is open is the spatially extended, pattern-as-subsystem, future-of-supply case. Also: by-product cross-feeding generates opportunities with no information (KL08), self-made cues are measured (KL09), and unbounded memory escalation exists only with heredity and a prescribed game (KL10). KL07 to KL11 added. The L004 agent used main arXiv addresses returned by searches after two mirror hosts were refused; that is within the fetching rule. Checkers told of the changes. L005, C1, C2 running.
- 2026-12-18 00:15 (Toronto). C2 merged: seven pages (3.1 to 6.2) checked, about 286 statements, 85 corrected, 5 removed. Consequential: (a) the forward-looking substrate record in M01 (0.47 to 0.77 bits) is not established, since the I001 review reads it as persistence of a slow field; (b) the unreviewed archive candidates P09 to P19 were sitting under 'Established' and are now in a separate block; (c) a reinvestment-removal test with variation fixed and no rule in bits does exist once, in K16 and K18, so that item is not open; (d) P03 is confirmed but narrowed, not contradicted. C2 has been resumed to apply the L004 changes. C1 and L005 still running.
- 2026-12-18 00:20 (Toronto). L005 merged, alerts renumbered C20 to C26. The programme's citations: 1 of 19 not supported (England 2013 for dissipative adaptation), 1 needs rewording (Lan 2012), 9 omit a condition; the E. coli square-root relation is the form of a bound. Logged as proposal N005 for the next programme revision. Also: whether matter adapted to a drive absorbs more or less work goes either way with no general criterion (C20); three results on the cost of holding a record exist, none universal (C24); no published correction covers our estimator near the ceiling, so calibrate on matched synthetic cases (C25). Checkers told. All groundwork sources are now digested; remaining: C1, C2's update pass, then gaps.md.
- 2026-12-18 00:27 (Toronto). Groundwork closed (D016). C1 and C2 merged: all fifteen leaf pages checked, roughly 520 statements, about 160 corrected. `knowledge/gaps.md` written. Started I002 (function in M01: does persistence depend on the relationship to the drive and on the record; twin-run sham; D0 as zero calibration) and I003 (derivation: ceiling on prediction of the altered part of the environment, and the reinvestment law with a ceiling the consumers produce). Next: review each when it returns, apply programme corrections (N005, D015) to the document, then rank 3.
- 2026-12-18 00:31 (Toronto). Programme document revised (document revision 41; snapshot `programme/2026-12-18-programme.md`): citation corrections, D015 stated in 1.4, N001 and N002 adopted as wording and a measurement rule, four testing conventions from earlier editions. Root and leaves unchanged. Decision D017; the full list is in `programme/pending-revision-2026-12-18.md`. Started I004 (neutral null for the frontier, a derivation). Sent I003 a pointer to information ratchets on a correlated tape as a possible exact setting for whether exploitation removes the pattern it uses. Running: I002, I003, I004.
- 2026-12-18 01:33 (Toronto). The server behind the session restarted at about 00:42 and stopped I002, I003 and I004; all three were resumed from their worktrees at 01:13 (about 30 minutes lost; pre-registrations and I002's restart facility were already committed). I003 returned and is with an independent reviewer. I004 returned and is with an independent reviewer. I002 still running. **New limit, from the owner at 01:32: an action raised a permission prompt. For the rest of the night no agent searches or fetches from the web, installs packages, or reads, writes or scans outside its own worktree (scratch under /tmp excepted); the coordinating session keeps its own commands inside the repository worktrees.** Novelty checks therefore rest on the agents' knowledge and are marked unverified; a literature pass is owed when the owner can approve fetches. Check-ins every 30 minutes from here, each to look for stopped agents and resume them.
- 2026-12-18 01:38 (Toronto). **Limit revised with the owner present.** The prompt at 01:32 was a request to read Wikipedia. The owner then set network access to all domains, and we tested: web search, web fetch (arXiv, Wikipedia) and the PubMed and bioRxiv connectors all ran without a prompt, from the coordinating session and from a subagent. Rule for the rest of the night: agents may use the search tool, the fetch tool and the connectors; no downloads from the shell (curl, wget, pip), no package installs, no reads or writes outside the agent's worktree apart from its own scratch. Fetch only addresses a search returned or the repository lists; a failed fetch is recorded and skipped. Connector limits found: PubMed Central returned no full text for Tagkopoulos et al. 2008 (publisher restriction); bioRxiv has no keyword search; neither covers arXiv. From the probe: Boyd, Mandal and Crutchfield 2017 (first third, through a tool's summary) supports the entropy-rate work bound and says a memoryless ratchet reduces its input's temporal correlations, which contradicts the pointer I gave I003 from memory. Passed to the I003 reviewer.
- 2026-12-18 01:47 (Toronto). I003 reviewed and assessed: supported, narrowed. Review found no algebraic error, three checks that could not fail, two headline claims too strong (one assumption as the cause of saturation; a graded sequence from depletion). Ledger: P20 to P23, X19, X20, KL12, KL13. Theorist asked to apply the seven required changes. Gap ranking revised. Started I005 (by-product chain, derivation). Running: I002 (builder), I004 (review), I003 (revision), I005.
- 2026-12-18 02:10 (Toronto). I003 revised after review and merged. I004 reviewed and assessed: supported, narrowed (P24, X21); three statements withdrawn, among them that 'the frontier moves while the simplest persist' lies outside the nulls: the neutral null produces it. Theorist is resolving the objections and adding `lib/frontier_null.py`. I005 (by-product chain) returned after 20 minutes and is with an independent reviewer. I002: pre-registered campaign complete, a calibration extension running. (The time in the previous note's gap-revision heading was a guess and has been removed.)
- 2026-12-18 02:17 (Toronto). I002 returned and is with an independent reviewer. Builder's result, unreviewed: under the Markov drive, breaking the relationship between pulses and drive costs 20 per cent of pulses over 200 time units, and all of it is tracking of the present feed level; the record away from pulses matters by at most 1.5 per cent and not specifically; removing advance information under the travelling drive did not lower persistence (test judged inconclusive). The constant-drive calibration failed its pre-registered rule and passed after a post hoc extension; the reviewer is asked to decide whether that is chance. Three results now name one variable, the lead between commitment and use, so I006 (a derivation on the commitment lead) is started. Running: I002 review, I005 review, I004 revision, I006.
- 2026-12-18 02:38 (Toronto). I004 revised and merged (lib/frontier_null.py, 12 tests pass). I005 reviewed and assessed: inconclusive. The review overturned the theorist's exclusion of by-products: with forecasters of limited memory upstream, deeper readers below secure 3.4 to 25 times what a one-symbol reader does, against about 1 in the passive chain (one reviewer's computation; P25). Theorist is applying eleven required changes. Started I007 to test P25 properly. Note for the checkpoint: I told the owner about the exclusion before review, marked unreviewed; it was reversed. Running: I002 review, I006, I005 revision, I007.
- 2026-12-18 03:16 (Toronto). I005 revised and merged. I006 (commitment lead) returned and is with an independent reviewer. Theorist's account, unreviewed: tracking suffices when the supply has one timescale; the lead is the turnover time of what is built and securing more shortens it; the loop through scale and lead is excluded in this setting; structure shorter than a crowd's lead stays private to whoever commits later; specific predictions for a displacement test in M01. Reviewer asked to press on whether any reasonable account of building reverses the sign. Running: I002 review, I006 review, I007. All three committing.
- 2026-12-18 03:22 (Toronto). I002 reviewed and assessed: supported, narrowed (P26, X24, X25). Reviewer regenerated ten histories bit for bit, ran 96 fresh calibration histories (the failed calibration was chance), and narrowed three readings: the drive effect is a forecast by persistence, which the programme's definitions count as valued predictive information; the own-record sham tested nothing; the advance-information test was confounded. Builder is applying seven required changes. Brief written for I008 (the reviewer's clean advance-information test), to start when the I002 branch is merged. Running: I002 revision, I006 review, I007.
- 2026-12-18 03:29 (Toronto). I006 reviewed and assessed: inconclusive (P27 to P29, X26, X27). One clean result: prediction beyond tracking matters only when the lead lies between modes of the supply. The exclusion of a loop through scale and lead was overturned: it holds only where loss per unit does not depend on size. Third exclusion tonight drawn from a special case; briefs now ask for the class a result covers and not for exclusions, and unreviewed headlines are no longer relayed as results. Theorist applying ten changes. Started I009 (durability, lead and forecasting under competition). I008 waits on the I002 merge. Running: I002 revision, I006 revision, I007, I009.
- 2026-12-18 03:43 (Toronto). I002 revised and merged; the switch-instant value under the persistent feed is about −20 per cent (the builder's twelve fresh histories; the reviewer's eight gave −13), zero under the unstructured feed. I006 revised and merged. I008 (clean advance-information test in M01) started. Running: I007, I008, I009.
- 2026-12-18 04:50 (Toronto). Synthesis of I002 to I006 written (`log/synthesis-2026-12-18.md`). I007 and I009 returned and each went to an independent reviewer; their headlines are not relayed until reviewed. A second server restart at about 04:48 stopped the I007 reviewer, the I009 reviewer and the I008 builder; all three were resumed automatically and each was told to check its worktree, and I008 to restart its campaign (background jobs die with a restart). I008 reports one of its three calibrations failed and that it is not reading the contrasts from that stage, as the design requires. Running: I007 review, I009 review, I008.
- 2026-12-18 05:26 (Toronto). I007 reviewed and assessed: supported, narrowed (P25 rewritten, P30, X28, KL14). The lead reproduces independently but is one robust step, not a sequence: a lagged response writes structure one step beyond its lag with no forecast; mixing between positions removes it; fitted recursive memory closes the need. The ratio of 17 to 25 I relayed earlier was inflated; like for like it is 2 to 3.4. Theorist applying changes. I008 returned and is under review; I009 under review. No new iterations from here.
- 2026-12-18 05:34 (Toronto). I007 revised and merged. I008 reviewed and assessed: inconclusive (P31, X29, X30). No response before a change in M01; the registered test was underpowered (13 per cent against a 1 per cent effect); the large edge asymmetry is retrospective; the failed calibration shows pulse numbers depend on a region's level history. Builder applying changes. I009 still under review.
- 2026-12-18 06:19 (Toronto). I008 revised and merged (24 library tests pass). I009 reviewed and assessed: supported, narrowed (P32, X31, X32). Timing signals rescue a design within a band of a few per cent and help the fast about twice as much as the slow; no loop where timing is the only decision, which largely entails it; with saturating uptake fast and slow coexist unaided. The measure of value changes to the value of information with both sides optimised. Theorist applying changes. Checkpoint finalised; gaps.md revised. A third restart at about 05:56 stopped the I009 reviewer, which repeated its interrupted runs.
- 2026-12-18 06:32 (Toronto). I009 revised and merged. All eight iterations of the night (I002 to I009) are reviewed, revised, assessed and on main. Nothing is running. Checkpoint final at `log/checkpoint-2026-12-18.md`; synthesis at `log/synthesis-2026-12-18.md`; gaps revised in `knowledge/gaps.md`. End of the overnight run.
- 2026-12-18 08:38 (Toronto). With the owner: the root restated (D018), document revised (revision 45), snapshot `programme/2026-12-18-programme-rev2.md`, gaps re-ranked against it. First target is now the premise of access.
- 2026-12-18 09:04 (Toronto). The owner supplied his own statement of the fundamental question after two restatements by the coordinating session had drifted. It is now `programme/FUNDAMENTAL-QUESTION.md`, verbatim, and governs (D019, README rule 10, brief template). **Anyone resuming this work: read that file first and do not paraphrase it.**
- 2026-12-18 09:12 (Toronto). At the owner's request the programme was audited against `programme/FUNDAMENTAL-QUESTION.md` and the alignment put up as pull request 1 (branch `programme/align-to-fundamental-question`): owner's statement as front matter, the one thing to show, new leaf 2.3 (localization), boundary of memory in section 5, order of inquiry from the curve, `programme/ALIGNMENT-AUDIT.md`, `REVIEWING.md`. `programme/programme.md` is now the living programme on main (a copy of the rev2 snapshot until the pull request merges). Merge is the owner's. Another reviewer will be pointed at it. Pull requests are opened with `gh api repos/lockhart-ai/research/pulls` (the GraphQL route is closed); review threads are read with `gh api repos/lockhart-ai/research/pulls/1/comments` and `/reviews`.
- 2026-12-18 09:28 (Toronto). Pull request 1 merged (D020). Reviewed by Astra in three rounds; eleven points in the first, two in the second, none outstanding. The two-pull-request workflow per iteration is adopted. Owed: ledger wording on returns at one temperature (D015, KL01, KL07), with the steady-state qualifier; the Claude document to be brought into line with `programme/programme.md`; a gap ranking against the fundamental question. Next: the proposal for the first demonstration, as pull request 2.
- 2026-12-18 09:47 (Toronto). `WORKFLOW.md` written and on main (D021): two pull requests per iteration, who merges, code standards (Python and Rust, meaningful names, readable). Pull request 2 opened: proposal for I010, the rising curve, on branch `I010-rising-curve-proposal`. Only a design calculation has been run (exact properties of four fuel sources and of finite tables; no population). Waiting for Astra's review. Still owed: ledger wording on returns at one temperature (D015, KL01, KL07) as a `fix/` pull request; the Claude document brought into line with `programme/programme.md`.
- 2026-12-18 10:14 (Toronto). Paused at the owner's request; the review watcher is stopped and nothing is scheduled or running. State: pull request 2 (I010 proposal) is open at revision 3, head 6fe7430 on `I010-rising-curve-proposal`. Astra reviewed twice (reviews 6412536046 and 6412725059); every point was accepted and answered; a third review is awaited, in particular on pooling scores by behaviour and verifying rare behaviours by held-out replay. Nothing registered has been run. To resume: read the pull request's reviews and threads, then set the five-minute watcher again (`WORKFLOW.md`). Still owed: the `fix/` pull request for ledger wording on returns at one temperature (D015, KL01, KL07); the Claude document brought into line with `programme/programme.md`.
- 2026-12-19 04:01 (Toronto). The owner supplied Takahashi and Hayashi 2026, arXiv:2602.05463. Read in full; note at `literature/notes/takahashi2026-physical-intelligence.md`; five leads added. It proposes bits-per-joule reporting for AI systems and has no mechanism for accumulation, so no alert. Its open-boundary result (information gained and dissipation inside a boundary decouple when fresh memory enters uncharged) is added to I010's declared limits on the proposal branch. Pull request 2 is unchanged since the pause: two reviews, head was 6fe7430. The review watcher remains off at the owner's request.
- 2026-12-19 04:42 (Toronto). Pull request 3 (reproduction track, D022) merged on the owner's go-ahead after one round of review by Astra: six points accepted, all numbers checked. Her review of the revision is outstanding. **No build is started**: the owner has more to settle first. Also open: pull request 4 (Astra's, on retained predictive information), reviewed by Pyxis with verdict accept with revisions and one point for the owner (the lead question of leaf 2.3); pull request 2 (I010) parked; a draft of `programme/FORMAL-STATEMENT.md` in progress on branch `programme/formal-statement`. The coordinating session now signs as Pyxis. The review watcher is off until the owner says a review is in.
