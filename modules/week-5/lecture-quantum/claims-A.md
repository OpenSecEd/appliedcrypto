# Claims A, wording for the notes

Status of the evidence: 23 December 2026. Keys are in `ltnotes.bib`, the
searches in `search-appendix-A.tex`.

## A1 Shor's algorithm (`app:shor`)

**Wording.** Shor's algorithm factors integers and computes discrete logarithms in
polynomial time on a quantum computer with error correction [Shor1997, Cai2024]. It
works for elliptic curves too [ProosZalka2003, RoettelerEtAl2017], so a large enough
quantum computer of that kind breaks RSA, Diffie-Hellman and elliptic-curve
cryptography alike.

**What is proved.** The running time is a theorem, not a heuristic [Shor1997;
Pilatte2026 Sec. 1.1]. It assumes gates that are reliable, or errors that are
corrected [Cai2024]. That the problems are hard for classical computers is *not*
proved. No polynomial-time classical algorithm is publicly known, neither for factoring
[BagourdEtAl2025 Sec. 3.A] nor for elliptic curves [BabbushEtAl2026]. Say "publicly":
in December 2026 two AI companies said that they had found weaknesses in some
cryptography in use, without saying in which [AnthropicOpenAI2026, CISA2026Joint] (see
B5).

**A surprise for students.** Elliptic curves fall to a *smaller* quantum computer than
RSA at the same classical strength, since their keys are shorter [ProosZalka2003].

**Qualifications.**
- With uncorrected noise in the gates the algorithm fails for large numbers [Cai2024,
  CaiYoung2025 (abstract)]. That is a reason for error correction, not a refutation.
- Regev's variant (2023) needs fewer gates per run; whether it helps in practice is
  "currently not clear" [Regev2025].

**Do not say.**
- That factoring is proved to be hard for classical computers.
- That Shor's algorithm breaks all cryptography: it applies to factoring and discrete
  logarithms.
- That larger RSA or curve keys are a realistic way out ("highly impractical"
  [RoettelerEtAl2017 Sec. 1]).
- That a quantum computer finds the factors by trying them all (see A5).

**Dropped.** The preprint arXiv:2510.06271 against Shor's algorithm: its author says
that it has an error in a fundamental lemma.

## A2 Resource estimates and hardware (`app:resources`), as of 23 December 2026

**Wording.** No quantum computer of today is near breaking a real key, but the machine
needed keeps shrinking on paper. For RSA-2048 the estimate was 20 million physical qubits
in 2019 [GidneyEkera2021] and under one million in 2025 [Gidney2025], on the same
assumptions about the machine. Estimates of 2026 run from about 11 000 atoms, which would
need about a century [CainEtAl2026 Fig. 3], to 381 000 qubits and 9 days
[MundadaEtAl2026]. In between: 102 000 atoms and 97 days [CainEtAl2026], under 100 000
qubits and a month [WebsterEtAl2026]. All rest on stronger assumptions than those of 2025.

**Wording, elliptic curves.** A 256-bit elliptic curve is an easier target than RSA-2048:
under half a million physical qubits. On a fast, superconducting machine the attack would
take about 20 minutes, or 9 to 12 if the machine is prepared before the public key is known;
on slow machines, such as those with atoms, between 14 hours and 12 days
[BabbushEtAl2026]. A preprint of December 2026 gets down to 21 seconds with several
prepared machines together [KhattarEtAl2026].

**Wording, hardware.** Today's most advanced processors have at most a few hundred
physical qubits [CainEtAl2026]; a chip with 1 121 has been built [MundadaEtAl2026
Sec. 1]. Error correction has been shown to work for storage: 101 physical qubits kept one
logical qubit, but computed nothing with it [AcharyaEtAl2025]. Shor's algorithm has
factored 15 and 21, but hardly 35, on machines available through the cloud
[BagourdEtAl2025].

**The point for the lecture.** From 2019 to 2025 the figure fell through better algorithms
and error correction alone. The lowest figures of 2026 also assume links between distant
qubits that have not been shown at scale. In neither case did new machines bring it down,
and fewer qubits on paper is not a date [Baradziej2026].

**Qualifications.**
- Always say physical (noisy) or logical qubits. RSA-2048 takes about 1 400 logical ones
  [Gidney2025].
- The estimates assume low error rates: about 0.1 per cent in most of them, but 0.05 in the
  processor and 0.01 in the memory in MundadaEtAl2026. With the rates measured on
  superconducting machines, about 0.4, one preprint gets 4.6 times more qubits
  [NasirAhmad2026].
- Fewer qubits cost time. In CainEtAl2026 RSA-2048 takes about 40 000 days with 11 000
  atoms, 10 000 days with 13 000 and 97 days with 102 000; the authors call the fast
  variants preliminary. "As few as 10 000 atoms" is for a curve, in about 1 000 days.
- The minutes for a curve are for one kind of machine that nobody has built; the times for
  slow machines come from a simplified model [BabbushEtAl2026 Fig. 14].
- Refereed: GidneyEkera2021, MundadaEtAl2026, BabbushEtAl2026, Baradziej2026,
  AcharyaEtAl2025. The others are preprints. Most authors work for companies in the field.
- BabbushEtAl2026 treats secp256k1, not P-256; same size. P-256 by name: CainEtAl2026,
  26 000 atoms and about 10 days.
- One refereed proposal changes quantum theory so that RSA-2048 can never be broken
  [Palmer2026]. A testable hypothesis, not accepted theory; no reason to wait.
- Search again before each time the course is given.

**Do not say.**
- A year. That was not investigated here.
- That RSA-2048 has been factored by a quantum computer. The claim from 2025 (annealing)
  concerns numbers of a special form.
- That 10 000 qubits are enough, without the assumptions and the run time.
- That a curve falls in minutes, without saying on what kind of machine.
- That P-256 is safer because a curve is stronger than RSA-2048 classically.

**Dropped.** Forecasts by experts and firms; the claim that 372 qubits could challenge
RSA-2048 (arXiv 2212.12372, disputed); arguments in unrefereed texts that quantum
computers cannot work; 23 000 cat qubits (arXiv 2610.37839: needs a bit-flip time over
10^8 times longer than measured); the run times for 139 000 to 471 000 qubits in
WebsterEtAl2026 (differ between versions).

## A3 Grover and the AES key length (`app:grover`)

**Wording.** Grover's algorithm finds an *n*-bit key with about 2^(n/2)
evaluations of the cipher instead of 2^n [Grover1996], and no attack that treats
the cipher as a black box does better [BBBV1997, Zalka1999]. But the evaluations
must be made one after another: S quantum computers are together only √S times
faster, not S times [Zalka1999, JaquesEtAl2020 Sec. 2.3].

**What it means for AES.** The halved exponent counts evaluations, not cost. If a run
may take at most about two years (a depth of 2^48) and errors must be corrected, an
attack on AES-128 is estimated to cost 2^121 qubit cycles, close to the 2^128 trials of
a classical search [NCSCGrover2024 Sec. 5.5, Table 8]. NIST says that AES can still be
used with 128, 192 or 256 bits, since quantum hardware will likely be dearer and the
algorithm must run serially [NISTPQCFAQ, an answer from 2018 that still stands], and the
UK's NCSC agrees that 128 bits are enough [NCSCUKNextSteps]. A 256-bit key is a margin:
Germany's BSI advises it for long-term protection [BSITR021021], France's ANSSI
encourages it "as a conservative measure" [ANSSI2023], and the NSA demands it for US
national security systems [CNSA2TLS].

**Replacement for the ciphers lecture** (`week-1/lecture-ciphers/contents.tex`, the
frame "Quantum threat: Grover's algorithm" and the prose after it):
- "A 256-bit key provides only 128-bit security against quantum attack" ->
  "Brute-forcing an *n*-bit key takes about 2^(n/2) evaluations, one after another."
- "to achieve 128-bit security against quantum adversaries, we need 256-bit keys" ->
  "AES-128 can still be used according to NIST; AES-256 gives a margin for data that
  must be protected for a long time."
- "simply doubling the key size suffices" -> "symmetric ciphers are much less
  affected, and AES needs no replacement."

**Qualifications.**
- "Close to classical" holds only for limited run times. The same table gives 2^113 at
  a depth of 2^56 and 2^105 at 2^64, but at the assumed 200 ns per step these runs would
  take about 460 and 117 000 years [NCSCGrover2024 Tables 1, 8]. Cycles and trials are
  also different units.
- With a depth of at most 2^40, attacking AES-128 costs about 2^117 quantum gates,
  against 2^83 without a limit [JaquesEtAl2020 Sec. 5]; a tool error made these figures
  somewhat low [JangEtAl2025]. NIST counts a classical search as 2^143 gates
  [NISTCall2022 Sec. 4.B.4].
- The other side: the first estimate advised moving away from 128-bit keys
  [GrasslEtAl2016], without counting a time limit or error correction.
- With many keys attacked at once, quantum search does better than for one key
  [BanegasBernstein2018]; the analysis is asymptotic.
- NCSCGrover2024 is a conference paper by agency staff, not official guidance.

**Do not say.**
- That AES-128 has 64-bit security against a quantum computer, or is broken.
- That 256-bit keys are *needed* for 128-bit quantum security.
- That doubling the key is always enough: a construction with a structure can lose
  more than half [BonnetainSchrottenloherSibleyras2022]. For AES itself no such
  attack on the full cipher was found [BonnetainNayaSchrottenloher2019].
- That NIST, BSI, ANSSI and NSA give the same advice.

**Dropped.** NSA's own CNSA 2.0 documents (media.defense.gov answers 403; an
Internet-Draft by NSA staff is cited instead).
Liao and Luo's cheaper AES circuits [LiaoLuo2025] are cited in the appendix from the
abstract only.

## A4 Hash functions and MACs (`app:hash`)

**Wording, hash functions.** Quantum computers do little to SHA-256. Finding a preimage
is a search, with the limits of Grover's algorithm: about 2^128 evaluations instead of the
classical 2^256. With error correction the cost is about 2^166 logical-qubit-cycles, a
measure of cost and not of time [AmyEtAl2017]. For collisions the figure
2^(n/3) is often quoted [BHT1998], but it needs a memory of the same size, and counted
in hardware and time it is no better than the classical attack [Bernstein2009].

**Wording, MACs.** HMAC is proved secure also against quantum adversaries, provided that
its compression function is itself secure against them [SongYun2017, HosoyamadaIwata2021
(both read in abstract only)]. CBC-MAC and GCM can be broken with few queries by
Simon's algorithm, but only if the device that holds the key answers questions asked in
superposition [KaplanEtAl2016]. Against a server that receives ordinary bits, these
attacks do not work as they stand; the known variants with ordinary queries, on other
constructions, are far from polynomial time [BonnetainEtAl2019 Sec. 1].

**Advice from the authorities.** The UK's NCSC: SHA-256 "is also not significantly
affected" [NCSCUKNextSteps]. NIST: category 2 for collisions, 5 for preimages
[NISTIR8547 Table 8]. BSI advises at least 384 bits for long-term protection where
collision resistance is needed [BSITR021021 Ch. 4]; ANSSI encourages SHA2-384
[ANSSI2023].

**Qualifications.**
- With few qubits and a classical memory of 2^(n/5), collisions take time about 2^(2n/5)
  [ChaillouxNayaSchrottenloher2017 (abstract)]: a real but small gain in time.
- A preprint of 22 December 2026 proves that fast quantum collision search needs
  exponential memory [DingEtAl2026]. One day old, not refereed: at most a remark.
- HMAC's proof assumes that the compression function is a quantum-secure pseudorandom
  function, and a fixed input length.
- The variants with ordinary queries use the same algebra: the Even-Mansour cipher falls in
  time about 2^(n/3) [BonnetainEtAl2019], which is still exponential.
- Dedicated quantum collision attacks reach 38 of SHA-256's 64 steps
  [HosoyamadaSasaki2021 (abstract)] and, since 2025, 39 [ZhouEtAl2025 (abstract)].

**Do not say.**
- That SHA-256 has 85-bit (or 128-bit) security against a quantum computer, without
  saying what is counted.
- That quantum computers break CBC-MAC or GCM, without naming the model.
- That hash functions must be doubled in length.

**Dropped.** Zhandry's and others' query bounds: read, not needed for the wording. The
proof in DingEtAl2026 was not checked.

## A5 Explaining amplitudes and interference (`app:explain`)

**Wording.** A quantum computer does not try all answers at once and pick the right one.
A superposition gives every possible answer an amplitude, a number that can be positive,
negative or complex, and a measurement returns a single answer, at random, with a
probability equal to the squared size of its amplitude [Aaronson2021]. The algorithm must
therefore make the amplitudes of wrong answers cancel and those of the right one add up
[Aaronson2021; Grover1996]. Large gains are known only for problems with the right
structure, such as factoring [Aaronson2021]; for plain search the gain is Grover's square
root [Grover1996, BBBV1997].

**A check students can do.** If all answers were tried at once, a search among N would
take one step. It takes about the square root of N, and that is proved to be the best
possible [BBBV1997].

**What students get wrong.** The average score on the question whether N qubits give out
only N bits was 54 % and 61 % after lectures, 97 % and 89 % after a tutorial
[HuLiSingh2024 Tables 2-3]. A good question to ask before telling: "How many bits do you
get out of a computer with N qubits?"

**Qualifications.**
- The study is small (35 and 18 students), before-and-after, without a control group.
- The percentages are average scores, not shares of students: a right answer with a faulty
  explanation gives half a point [HuLiSingh2024 App. B].
- Where the speed-up comes from is debated among philosophers and in textbooks
  [Cuffaro2012]; that a measurement gives one answer is not.

**Do not say.**
- "Tries all keys (answers) at the same time", "computes in parallel universes".
- "N qubits store 2^N bits."
- That research shows that the interference explanation teaches better: no such study
  was found.

**Dropped.** Mermin's textbook (quoted second-hand in Cuffaro2012 only); Deutsch 1985 (no
readable copy); the study of security experts' misconceptions (EuroUSEC 2024,
10.1145/3688459.3688468, abstract only: 19 interviews, does not name the slogan).
