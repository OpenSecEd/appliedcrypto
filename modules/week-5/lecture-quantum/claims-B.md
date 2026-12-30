# Claims B, wording for the notes

Status of the evidence: 23 December 2026. Keys are in `ltnotes.bib`, the
searches in `search-appendix-B.tex`.

## B1 Harvest now, decrypt later (`app:hndl`)

**Wording.** An adversary can record encrypted data today and decrypt them when
a large enough quantum computer exists: *harvest now, decrypt later*
[NISTIR8547]. Data that must stay secret for a long time are therefore at risk
already when they are sent, before any such computer has been built.

**On evidence.** Whether anyone does this systematically is not publicly known:
Europol finds "no clear evidence that HNDL is being systematically exploited at
scale" [EuropolHNDL2026]. One model (a preprint) finds storage cheap for a state
[BlancoRomero2026HNDL]; the UK's NCSC thinks that the attack is only likely to pay for
very high-value information [NCSCUKNextSteps].

**On signatures.** Signatures are not at risk in the same way [NISTIR8547, Sec. 3]. When
somebody logs in, the signature must be secure at that moment, and one forged later is of
no use against a check that was made earlier [NISTIR8547, Sec. 3.1.2, on authentication].
There are two exceptions:
- keys that are still trusted when the quantum computer exists, such as those that check
  firmware [NCSCUKNextSteps, BSIPostQuantum, Karagiannis2026HNFL];
- signatures that are checked again later, for example on a contract **[inference]**. NIST
  lists document signing as a use of RSA and ECDSA [NISTIR8547, Sec. 3.1.4], but does not
  discuss this risk there.

**A historical example.** The US copied Soviet telegrams during the Second World
War and began to read them in 1946 [DOEVenona]. The cause was an error in
the use of one-time pads, not a new computer.

**Qualifications.**
- The NCSC's words are "only likely to be worthwhile for very high-value information"
  [NCSCUKNextSteps].
- The NSA may keep data that seem to be encrypted for as long as they are of use in
  cryptanalysis, but the rule that was read covers only data acquired under Section 702
  (foreigners outside the US) [NSAMinimization2024]. It permits storage; it does not show it.
- A US commission says that "evidence suggests that China is pursuing" it
  [USCC2026HNDL], but shows no documented case.
- The cost model leaves out the cost of getting at the traffic, and is a preprint.
- NIST calls the change of signatures urgent too, because it takes longer.

**Do not say.**
- That the attack is known to happen, or that "everything is being recorded".
- That signatures can wait, or that they are not affected at all.
- That all data are at risk: data that lose their value quickly are not.

**Dropped.** NSA's own warning (CNSA 2.0 documents): media.defense.gov refuses
automated access. The UK Parliament's research note "How could quantum computers
undermine digital security?" (doi:10.58248/rr112): the site refused access.
Kagai et al. (doi:10.3390/telecom6040100): full text refused.

## B2 The standardised algorithms (`app:pqstd`)

**Wording.** NIST published three post-quantum standards in August 2024. ML-KEM is
used to agree on a key, ML-DSA and SLH-DSA are used to sign
[FIPS203, FIPS204, FIPS205]. ML-KEM and ML-DSA are believed to be secure because no
efficient way is known to solve noisy linear equations over certain polynomials
(*Module Learning with Errors*). ML-DSA also relies on a variant of a second lattice
problem, *Module Short Integer Solution* [FIPS204, Sec. 3.2]. SLH-DSA relies only on
properties of hash functions.

**On sizes.** For ML-KEM and ML-DSA the price is mainly size [Demir2026]; SLH-DSA is also
much slower than ML-DSA [NCSCUKNextSteps]. A key exchange with ML-KEM-768 sends 2272 bytes,
against 64 for X25519. With the smallest parameter sets, a signature takes 2420 bytes with
ML-DSA-44 and 7856 with SLH-DSA-128s, against 64 with ECDSA (P-256) and 384 with RSA-3072
[FIPS203, FIPS204, FIPS205, RFC7748, RFC7518, RFC8017]. The full table is `tab:pqstd-sizes`.

**On later standards (23 December 2026).** NIST has also selected HQC, a key
encapsulation mechanism based on error-correcting codes, and FN-DSA (Falcon), a
signature scheme based on lattices. Neither is published, not even as a draft
[NISTIR8545, NISTIR8547, Perlner2026FNDSA].

**On how sure we are.** In November 2026 a quantum algorithm was published that
solves Module-LWE much faster than was thought possible when the polynomials grow. It
is far slower than known attacks at the sizes that ML-KEM and ML-DSA use, and NIST
keeps its standards [Anthropic2026Lattices, CIRG2026Lattices, CRYSTALS2026Statement,
NISTStatement2026].

**Qualifications.**
- "No efficient way is known" holds for the parameters in use. See B3.
- *Levels.* NIST gives ML-DSA-44 and SLH-DSA-128s 128 bits of classical strength, and
  ML-KEM-768, its recommended default, 192 [NISTIR8547, Tables 3 and 5]. X25519 aims at about
  128 [RFC7748, Sec. 1], so the key exchanges are compared as they are used, not at the same
  level. ML-KEM-512 would send 1568 bytes.
- FIPS 203 and 204 have lists of potential corrections. None changes an algorithm or
  a size.
- HQC's sizes are those of the submission and can change.
- Anthropic also makes the AI model that wrote this review. The judgement of the
  attack is therefore cited from CIRG, the CRYSTALS team and NIST.

**Do not say.**
- That post-quantum algorithms are proven secure, or "quantum-proof".
- That no quantum speed-up is known for lattice problems: untrue since November 2026.
- That ML-KEM is a drop-in key exchange like Diffie-Hellman: it is an encapsulation
  mechanism, where one party sends a key and the other a ciphertext.
- 3293 bytes for the middle signature size: that is Dilithium before the standard.
- That FN-DSA (FIPS 206) or HQC is a standard.

**Dropped.** The number of attempts when ML-DSA signs (the standard's figures are about
to be corrected).

## B7 Commitments, zero-knowledge proofs, MPC (`app:pqprim`)

**Wording.** What rests on discrete logarithms falls with them; what was hidden
unconditionally stays hidden; and what rests on hash functions is believed to stand. With a
large quantum computer the committer can open a Pedersen commitment to anything, but the
commitment still hides its content perfectly [Pedersen1991]. With such a computer, anyone who
sees a public key in Schnorr's protocol can compute the secret and pass as the prover
[Schnorr1991].

| Building block | Rests on | Against a quantum attacker | Sources |
|---|---|---|---|
| Pedersen commitment | discrete log (binding only) | binding falls, hiding stands | Pedersen1991 |
| Hash-based commitment | hash function | believed to stand | Unruh2016Binding |
| Schnorr's protocol, signatures | discrete log | soundness falls: the secret can be computed from the public key | Schnorr1991 |
| Short proofs from pairings or discrete logs | pairings, discrete log | soundness falls; what was hidden unconditionally stays hidden **[inference]**, see C1 | BenSasson2019 |
| STARK, other hash-based proofs | hash function | plausibly stand | BenSasson2019 |
| Fiat-Shamir | hash function | soundness and proof of knowledge stand if the protocol's do, in the quantum random-oracle model | Don2019 |
| Oblivious transfer from Diffie-Hellman | discrete log | falls | ChouOrlandi2015 |
| Oblivious transfer from lattices | lattice problems | believed to stand | Peikert2008 |
| Garbled circuits | their parts | stand if transfer and encryption do | Buscher2020 |
| Shamir's secret sharing | nothing | stands | Pedersen1991 (Sec. 4.1) |

**A link to harvest now, decrypt later.** Hiding must last as long as the secret; binding
only until the opening. So a Pedersen commitment opened today is fine
[Jakobsson2026PiB], but an old, unopened one can be opened to anything later.

**Qualifications.**
- "Not based on discrete logs" is not a proof of security: there are constructed examples
  where classically secure proofs and commitments fail [Ambainis2014].
- The result on garbled circuits holds for parties who follow the protocol.
- The comparison of proof systems is by the designers of STARKs.

**Do not say.**
- That zero-knowledge proofs, or MPC, are broken by quantum computers as such.
- That a quantum computer reveals what is inside a Pedersen commitment.
- That old Schnorr transcripts leak: what gives the secret away is the public key.

**Dropped.** The impossibility of homomorphic encryption over groups against quantum
attackers (doi:10.1007/978-3-642-54631-0_32): only the abstract was read, and it is not
needed. Shamir 1979 in the original: ACM refused; his result is quoted from Pedersen.

## B3 Confidence in lattices; broken schemes; hybrids (`app:lattice`)

**Wording.** As of December 2026 no practical attack on ML-KEM or ML-DSA has been confirmed
[CIRG2026Lattices, CRYSTALS2026Statement]. But schemes studied for over ten years do fall: in
2022 the lowest security level of Rainbow, from 2005, was broken over a weekend on a laptop
[Beullens2022], and that of SIKE, built on a protocol from 2011, in ten minutes on one core
[CastryckDecru2023]. Both were late in NIST's process, and neither attack needs a quantum
computer. A hybrid therefore combines a post-quantum scheme with a
classical one, so that an attacker must break both [Giacon2018, NISTIR8547].

**On 2026.** Three results lowered the confidence in post-quantum schemes:
- HAWK, a lattice signature, was withdrawn in July. A new attack about halves the block size
  that is needed to recover a key, and larger parameters would make HAWK uncompetitive
  [HawkWithdrawal2026].
- Germany's BSI advises against Classic McEliece in new developments since the autumn, though
  it knows of no practical attack on the parameters that it had recommended
  [BSIMcEliece2026].
- A new quantum algorithm for structured lattices came in November, far from practical for
  ML-KEM and ML-DSA [Anthropic2026Lattices, CIRG2026Lattices]. NIST "remains confident"
  [NISTStatement2026]. Independent cryptographers expect the attack to be improved, and advise
  the highest security level that each application can support [CIRG2026Lattices].

**On the other side.** Hybrids add complexity, which brings its own risks, and they mean a
second change later [NISTIR8547, NCSCUKNextSteps]. NIST leaves the choice to the application;
BSI recommends hybrids [BSIPostQuantum].

**Qualifications.**
- SIKE and Rainbow do not rest on lattices; their fall says that well-studied assumptions can
  fail, not that lattices will.
- Rainbow was broken at the lowest level of its second-round parameters. SIKE fell at every
  level, the highest in about three hours [CastryckDecru2023].
- For HAWK, the claim that the proposed sizes are still impractical to attack was found only
  with the company behind the attack, so it is not in the wording.
- Known classical attacks gain about one bit from the ring structure of ML-KEM [Hou2026Ring].
- Announced quantum algorithms for lattices have been withdrawn or refuted within days
  [Fernandez2026]. One preprint against ML-KEM stands unconfirmed [Luo2026].
- A hybrid is secure if one part is only when the secrets are combined correctly.

**Do not say.**
- That the lattice problems are proved hard, or that ML-KEM is "quantum-proof".
- That the result of November 2026 breaks ML-KEM, or that it does not matter.
- That McEliece is the safe alternative to lattices.
- That a hybrid protects against a quantum computer if the post-quantum part falls.

**Disclosure.** The attacks on HAWK (2026) and on structured lattices (November 2026) come from
Anthropic, which makes the model that wrote this review. Their importance is therefore cited
from the designers, NIST and independent cryptographers.

**Dropped.** The NSA's position on hybrids: its documents refused automated access.
A claimed "slightly subexponential" classical attack on structured lattices, mentioned by
CIRG: no primary source found.

## B4 Deployment (`app:deploy`)

**Wording.** Hybrid key agreement is already in everyday use. In September 2026 about 70 % of
the browser traffic at Cloudflare used it [CloudflareVisibility2026], and in March 2026 half
(49 %) of 684 494 much visited web domains that use TLS 1.3 chose it by default, up from 31 % in July 2025
[Wickramasinghe2026]. OpenSSH, Signal and iMessage use hybrids too
[OpenSSHPQ, SignalPQXDH, SignalSPQR2025, ApplePQ32024]. Authentication is still classical
almost everywhere: three measurements of web servers in 2026 found no post-quantum
certificates or signatures in use [Wickramasinghe2026, Loizou2026, Dubey2026].

**On TLS.** X25519MLKEM768 (RFC 10024, August 2026) runs X25519 and ML-KEM-768 side by side
and uses both secrets as input to the key schedule [RFC10024].

**On Signal.** PQXDH (2023) protects the start of a conversation against harvest now, decrypt
later. The Triple Ratchet (October 2025) adds a post-quantum ratchet next to the Double
Ratchet, so that keys are renewed post-quantum as well [SignalSPQR2025].

**Qualifications.**
- Give date and unit: traffic, front servers and origin servers differ (70 %, 49 %, 15 %).
- By the authors' estimate, 94 % of the domains with hybrids have settings that are managed by
  the provider of the infrastructure, not by their owner
  [Wickramasinghe2026].
- Mail: 6.4 % against 44 % for the web, British organisations, 2026 [Loizou2026].
- PQXDH's first specification had flaws that formal analysis found; not exploitable in the
  application, and fixed [Bhargavan2024].

**Do not say.**
- "70 % of the web is quantum-safe": one operator's traffic, key agreement only.
- That Signal or iMessage are fully post-quantum: authentication rests on elliptic curves
  [SignalPQXDH, ApplePQ32024].
- That the Triple Ratchet covers all Signal sessions: it started with new ones, and no
  statement of completion was found.

**Dropped.** Radar's figure for December 2026 (automated access refused). A secondary site
gives 71.2 % for October 2026 from the same source; not cited.

## B5 Migration timelines (`app:timelines`)

**Wording.** Sweden's National Cyber Security Centre recommends that the transition is
finished by the end of 2035, and by the end of 2030 for information that stays sensitive for
more than ten years [NCSCSE2026Recommendations]. The EU roadmap has the same two dates, for high-risk uses (2030)
and medium-risk uses (2035) [EURoadmap2025]. NIST deprecates RSA and elliptic curves after 2030
and disallows them after 2035 [NISTIR8547], and said on 3 December 2026 that a "more aggressive"
timeline is coming [NISTStatement2026].

**On the pace.** The Swedish centre said on 3 December 2026 that its dates stand, but that the
transition should be accelerated as far as is safely possible [NCSCSE2026Faster].

**On whether it will be met.** The Riksbank's survey in spring 2026 found a risk that important
financial institutions will not be ready in time [Riksbank2026FSR].

**Qualifications.**
- The Swedish and EU documents are recommendations. NIST's rules bind US federal agencies.
- US high-value and high-impact systems: key establishment by the end of 2030, signatures by
  the end of 2031 [EO14412]. UK: most important parts by 2031, all by 2035 [NCSCUKTimelines].
- "Deprecated" is not "forbidden": NIST disallows only after 2035.
- Check for NIST's revised timeline just before the lecture.

**Do not say.**
- That RSA is forbidden from 2030, or that Swedish law requires the change by a date.
- That AI has broken RSA or elliptic curves. US agencies say that discoveries affect "some
  cryptography currently in use" without an immediate, widespread threat [CISA2026Joint]. What
  was found is not published.

**Disclosure.** Anthropic, which makes the model that wrote this review, is one of the two
companies behind those discoveries. Cite the authorities for the assessment.

**Dropped.** The NSA's CNSA 2.0 dates and its advisory of 2 December 2026: only secondary
accounts could be read. MSB: no document of its own found; the recommendations are from the
National Cyber Security Centre at FRA. The EU Quantum Act proposal and the certification
group's list of mechanisms: secondary sources only.

## B6 Side channels in post-quantum implementations (`app:sidechannels`)

**Wording.** A hard problem does not help if the program leaks the key. KyberSlash (2023-2025):
Kyber's reference code divided a secret value by a constant. The source code was meant to run
in constant time, but with some compiler settings, such as optimising for size (`gcc -Os`), the
result was a division instruction whose time depends on the value. The secret key was recovered
in minutes to hours [KyberSlash2025].

**On the lesson.** Constant time is a property of the compiled program on a given processor, not
only of the source code. In 2024 the Clang compiler turned other branch-free code in the same
library into a branch on a secret [Purnal2024Clang]. Use a maintained library.

**On power consumption.** Masking protects against power analysis at a cost: 3.5 times slower
decapsulation with first-order masking of Kyber on a Cortex-M4F [Bos2021Masking]. A shared key was still
recovered from a single trace of a masked encapsulation, in 91 % of cases [WangDubrova2024].
The authors of that attack are at KTH.

**Qualifications.**
- KyberSlash was shown on a Raspberry Pi 2 and a Cortex-M4 and has been repaired. In a
  pre-registered test, nine current implementations showed no difference in time with invalid
  ciphertexts. With valid ones all nine differed by a few cycles; for seven of them this
  disappeared in a matched control, so it is at least largely an effect of the measurement
  [Anne2026Phantom, not refereed].
- The factor 3.5 is for that processor and the lowest order of masking; on a Cortex-M0+ it was
  2.2 [Bos2021Masking].
- The code, not the scheme ML-KEM, was at fault.
- Timing can be measured by whoever sends the ciphertexts; power needs access to the device.
- Also HQC: key recovered through the cache [Huang2023HQC].

**Do not say.**
- That KyberSlash broke ML-KEM or Kyber.
- That side channels are special to post-quantum schemes [Nutu2026, abstract only].
- That constant-time source code, or masking, settles the matter.
- That such attacks have been seen against deployed systems: none was found.

**Dropped.** How many distributed packages still contain the division: only a data set was
found, not the paper. The comparative review's figure of 3.5 to 3.8 for masking (abstract
only); the primary source is cited instead.
