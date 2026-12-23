# Claims C: anonymous credentials when post-quantum cryptography is required

Evidence dated 23 December 2026. Keys refer to `ltnotes.bib`. The searches are in
`search-appendix-C.tex`. **[inference]** marks what is our own reasoning and not said by a
source; "abstract" after a key means that only the abstract was read.

## Direct answer to the question

The idea is sound in direction, and the commitment trade-off explains why: choose the side
that hides unconditionally and binds computationally. BBS proofs hide even from unlimited
computing power [IRTFBBS16], so recorded showings stay anonymous. Unforgeability rests on
discrete logarithms, but matters only while a credential is accepted [BormannLehmann2026].

Two changes. What must be short-lived is the **issuer's** key, and the scheme's fixed
parameters must be considered too **[inference]**. And it helps only if breaking a key takes
longer than it is accepted. A fast machine, prepared in advance, is estimated to need 9
minutes on secp256k1; for the larger curve in BBS the additional cost is "modest"
[BabbushEtAl2026]. So this is a stopgap.

Must issuing be anonymous too? Not for a credential in the user's name: the cryptography
hides which showing belongs to which issuing [Lehmann2026Translation]. Yes, if the right to
the credential is itself anonymous **[inference]**. But if each *showing* needs a PQC key in
the user's device, the showing needs a proof about that key; a 2026 preprint makes it
cheaper [DragoneEtAl2026, abstract].

Pseudonyms, tags and encrypted identities often hide only computationally. Time can also link
issuing to showing [PashalidisMitchell2006]. We found no analysis of this exact combination.

## C1 What the classical systems rest on (`app:ac-everlasting`)

**Organising idea: hiding against binding.** A commitment cannot hide and bind
unconditionally at once [Thaler2022, Sec. 12.3]. One must choose:

| Commitment | Binding | Hiding | When discrete logarithms fall |
|---|---|---|---|
| Pedersen | computational | perfect | content safe, can be opened to anything [Pedersen1991, Thaler2022] |
| ElGamal | perfect | computational | content readable, cannot be changed [RuffingMalavolta2017] |

Proofs have the same choice. An *argument* is sound only against bounded provers, but can be
perfectly zero-knowledge. A *proof* is sound against everybody, but statistical
zero-knowledge proofs are unlikely to exist for NP-complete problems [Thaler2022, Sec. 3, 11].

**Wording.** In anonymous credentials of the BBS type, the discrete logarithm protects the
issuer against forged credentials. It does not protect the user's anonymity, which holds
whatever the adversary can compute, as long as only the proof is shown. Pseudonyms, tags and
encrypted identities that rest on discrete logarithms can be linked later.

**Does everything the verifier sees lie on the hiding side?** In the core, yes. In common
additions, no.

| What the verifier sees | Hides | Source |
|---|---|---|
| BBS proof | unconditionally | IRTFBBS16, Sec. 6.10 |
| Showing in Camenisch-Lysyanskaya 2001 | statistically | CamenischLysyanskaya2001 |
| The same, with an encryption of the pseudonym so that anonymity can be revoked | computationally (Cramer-Shoup encryption) | CamenischLysyanskaya2001, Sec. 7.2 |
| Group signature with the signer encrypted for a tracing authority | computationally (Decision Linear) | BonehEtAl2004 |
| Pseudonym for one verifier, added to BBS | computationally (discrete log) | IRTFBBSNym03, Sec. 9.1 |
| Tag that limits the number of uses, from a pseudorandom function | computationally | ChairattanaEtAl2025 |
| Randomised Camenisch-Lysyanskaya signature shown openly | computationally (decisional Diffie-Hellman) | PointchevalSanders2016 |
| Schnorr signature from a blind signing protocol of 2024 | computationally; "harvest now, link later" | DellaMonicaVisconti2026 |

**So the framing holds with one rule: anonymity is as strong as the weakest value shown**
**[inference]**. One unconditional proof does not help if a pseudonym is sent beside it.

**Qualifications.**
- The issuer's *signature* is not a commitment. Forging it (q-strong Diffie-Hellman
  [TessaroZhu2023]) is a second way to cheat beside breaking the proof. The two have the same
  time limit, so the framing survives **[inference]**.
- The BBS pseudonyms can be given a limited protection: linking stays impossible as long as
  the user has made at most N pseudonyms, N chosen at the start. The draft says that the
  proof is still to be written [IRTFBBSNym03, Sec. 9.1].
- *Fiat-Shamir.* The hash function makes soundness computational in every case
  [RuffingMalavolta2017]; it survives quantum attacks if the underlying protocol does
  [Don2019]. Zero knowledge is kept if the hash behaves like a (programmable) random oracle
  [Thaler2022, Sec. 11.1]. "Unconditional" is therefore a statement in that model
  **[inference]**.
- *Randomness.* The BBS draft requires a cryptographically secure pseudorandom generator
  [IRTFBBS16, Sec. 6.8]. In running code, hiding is thus as good as that generator: a
  symmetric assumption, not a discrete logarithm **[inference]**.
- The BBS *signature* is not hiding, only the *proof* is [IRTFBBS16, Sec. 6.10].

**Do not say.**
- That anonymous credentials are broken, or safe, against quantum computers without naming
  the property.
- That all systems based on discrete logarithms have unconditional anonymity.
- That a proof can never be both statistically sound and statistically zero-knowledge. The
  limit concerns general (NP-complete) statements.

## C2 What a future quantum computer can do with recordings (`app:ac-everlasting`)

**Wording.** Forgery needs a quantum computer while the credential is still accepted.
Linking can be done afterwards, from recordings, if the anonymity rests on a computational
assumption. So anonymity must be quantum-safe today; unforgeability must be so when the
quantum computer arrives [ChairattanaEtAl2025, BormannLehmann2026]. In the terms of C1: binding
has an expiry date, hiding has none.

This is the same division as between encryption and signatures: NIST says that
authentication is secure as long as the algorithms are secure when it is performed
[NISTIR8547, Sec. 3.1.2]. Sixteen cryptographers said the same of credentials in 2024, with
an exception for uses such as long-term archiving [BaumEtAl2024]. A showing that is kept as
evidence is such a case **[inference]**.

**Qualifications.**
- The channel is another matter: attributes sent under a classical key exchange can be
  recorded and read later. The channel needs a post-quantum key exchange **[inference from
  B1]**.
- What can be linked afterwards is the exceptions in C1: encrypted identities, pseudonyms and
  tags in old recordings, if they rest on discrete logarithms **[inference]**.

**Do not say.** That "harvest now, decrypt later" threatens all anonymous credentials, or none.

## C3 A short-lived discrete-log key (`app:ac-shortlived`)

**Wording.** Short-lived discrete-log keys limit what a broken key is worth, but they are
safe only as long as breaking a key takes longer than the key is accepted. That is an
assumption about machines, not about mathematics. In the terms of C1: binding must last as long
as the key is accepted, and the short lifetime is meant to make that short.

**(a) Which key.** The issuer's **[inference]**. Who can compute the issuer's secret key can
issue credentials to anybody [IRTFBBS16, Sec. 6.10]. Consequences, all **[inference]**:
- What counts is not that the issuer deletes the secret key, but that verifiers stop
  accepting the public key.
- The issuer signs each new public key with a long-lived PQC signature key. That key is the
  trust anchor, and it is where PQC is indispensable.
- The user's own short-lived secret is not the crux. It is never shown, and a break of the
  issuer's key makes it irrelevant.
- Other fixed public values must be fresh too. BBS uses constant generators
  [IRTFBBS16, Sec. 4.1.1], and parameters that never change can be broken once for all later
  use [BabbushEtAl2026]. The closest analysed construction draws fresh ones for each proof
  [BootleEtAl2020].
- A credential valid for years becomes a long-lived PQC-signed entitlement, from which
  short-lived credentials are fetched again and again.

**(b) Has it been proposed?** The parts, not the whole.
- Bootle et al. (2020) build group signatures and attestation whose secrecy is
  quantum-safe, while soundness rests on a discrete logarithm that is fresh per proof and
  must be solved within a set time [BootleEtAl2020]. The long-lived secrets rest on lattices.
- "Quantum annoying" protocols force one discrete logarithm per attack
  [EatonStebila2021, abstract].
- For vehicles, a 2026 prototype keeps ECDSA for short-lived pseudonyms and uses
  post-quantum signatures for long-lived certificates [FikryEtAl2026, abstract]. That is the
  teacher's division, but without attributes or zero-knowledge proofs, and there it is the
  user's key that is short-lived.
- We found no work on short-lived *issuer* keys for attribute-based credentials against
  quantum computers (850 works found, 183 of them screened; ten web searches).

**(c) Is "longer than its use" safe?**
- For: it is the accepted reasoning as long as no such computer exists [NISTIR8547,
  BormannLehmann2026].
- Against, once it exists: about 9 minutes for one key of a 256-bit curve (secp256k1) on fast
  architectures, if part of the work is done before the key is known (a *primed* machine), and
  about 14 hours to 12 days on slow ones [BabbushEtAl2026] (journal, August 2026; we read the
  arXiv version of 15 April 2026).
- These times are not for the curves that BBS uses. Pairing curves such as BLS12-381 are
  larger and "may require a somewhat larger" machine. That is no protection: the authors
  "estimate that the additional resource cost is modest" and expect the first such machines to
  reach them. They give no estimate of the time [BabbushEtAl2026].
- A preprint of 8 December 2026 says under a minute with several machines (same curve), and,
  about cryptocurrencies, that fast processing and single-use accounts "cannot substitute for
  post-quantum digital signatures" [KhattarEtAl2026].
- So keys that live a day could perhaps withstand slow machines, but should not be trusted
  against fast ones **[inference]**.

**The price.** Changing keys often is "a trade-off between Client privacy and Issuer
security" [RFC9576]: the users of one key are the crowd one hides in. All users must also
get the same key, or the key itself identifies them [RFC9576].

**Do not say.**
- That the scheme is secure because the key is thrown away.
- That it has been proved secure, or that anyone has shown it insecure.
- The minutes and days as facts about existing machines: they are estimates.
- "BBS is broken in 9 minutes": wrong curve, and only for a primed machine. Nor that its
  larger curve makes BBS safer.

## C4 Must the step from PQC key to credential be anonymous? (`app:ac-issuance`)

**Wording.** Issuing: no, if the credential is in the user's name. But if each showing needs a
PQC key in the user's device, the showing needs a proof about that key; a 2026 preprint makes
that proof cheaper [DragoneEtAl2026, abstract].

| Case | Must issuing be anonymous? |
|---|---|
| The credential is issued in the user's name (identity card, student card) | No. The issuer may know who gets it. What must be hidden is which issued credential is shown, and the zero-knowledge showing does that even when issuer and verifier compare notes [Lehmann2026Translation, BormannLehmann2026] |
| Every showing needs a key in the user's device | No, but the *showing* must be: a PQC device key shown openly would identify the user, so something must be proved about it (point 4) |
| The right to the credential is itself anonymous | Yes: the step needs a post-quantum proof (point 5) **[inference]** |

In the terms of C1: the step is safe when all that connects issuing and showing lies on the
unconditionally hiding side. A PQC signature at issuing is binding, and should be: it is seen
by the issuer only **[inference]**.

**Points 1-3 and 6 can spoil even the first case; 4 and 5 are the other two:**
1. *Time gives it away.* A credential is often shown soon after it was issued, and issuer
   and verifier can then link by time although the cryptography is perfect
   [PashalidisMitchell2006]. Short lifetimes force this pattern **[inference]**.
   Remedies: fetch in advance, random delays, common validity periods.
2. *The crowd is small.* A validity time acts as an extra attribute
   [PashalidisMitchell2006]; so do attributes and network addresses
   [Lehmann2026Translation].
3. *The design claims more than it proves.* A system said to be unlinkable was linkable by
   its issuer [YangEtAl2005].
4. *Every showing needs a device key.* Device binding requires a fresh contribution from the
   device [FriedrichsEtAl2026]. With an ordinary ML-DSA key that means a costly
   zero-knowledge proof about the signature. A December 2026 preprint changes ML-DSA slightly
   so that a signature can be shown openly under a rerandomised key. A proof is still needed,
   but only that the key was rerandomised correctly [DragoneEtAl2026, abstract]. **Here the
   objection holds, for the showing.**
5. *The entitlement is itself anonymous*, such as an anonymous PQC credential. Then the step
   needs a post-quantum proof, and the detour gains less **[inference]**.
6. *Batch issuance without zero knowledge.* Single-use credentials stop verifiers from
   linking, but the issuer can still trace them [Lehmann2026Translation].

**Do not say.** That blind issuance alone gives anonymity, or that it hides *that* a user
fetched a credential: the issuer sees that.

## C5 Post-quantum anonymous credentials today (`app:ac-pq`, hiding: `app:ac-hiding`)

**Wording.** Anonymous credentials that are fully post-quantum exist as research prototypes.
Showings with attributes are roughly a hundred to several hundred times larger than with BBS+
(our ratio, from the table: 80 and 200 KB against 272 bytes, or 592 with ten hidden
attributes). Tokens and anonymous credits are estimated at 4 to 12 KB. We found none that is
standardised (December 2026).

| Approach | Size of a showing | Time | Status and date | Source |
|---|---|---|---|---|
| BBS+ (classical baseline) | 272 bytes + 32 per hidden attribute | under 2 ms | draft specification | EUTS4 |
| Lattices | under 80 KB | about 0.5 s | implemented, peer-reviewed, 2024 | ArgoEtAl2024 (abstract), Cloudflare2025AC |
| STARK over a modified ML-DSA | 112 KB (token) | 0.66 s | proof of concept, 2023, reported 2025 | Cloudflare2025AC |
| Hash-based proof over ML-DSA-44, device-bound | about 200 KB | about 15 s, unoptimised | preprint, Nov 2026 | Feneuil2026 (abstract) |
| UOV with VOLE in the head (tokens, credits) | 4.3 to 12 KB, public key 46.6 KB | a few ms | developers' estimate, Nov 2026 | Cloudflare2026MOLE |
| Hash-based proof over ECDSA | not compared here | -- | peer-reviewed, 2026; **forgery not post-quantum** | FrigoShelat2026 (abstract) |

**Qualifications.**
- The rows are not like for like: different features, machines and security levels.
- Efficient lattice systems rest on new assumptions that need "more time to study"
  [BormannLehmann2026]. B2 and B3 report the debate on lattices of autumn 2026.
- The UOV figures lack security proofs, and the analysis of such systems is "still relatively
  immature" [Cloudflare2026MOLE].

**Do not say.** That they do not exist, that they are practical, or any size without its date
and its feature set.

**Do the post-quantum systems hide unconditionally?** Often not, by choice of efficiency.

| System | Hiding of commitments and proofs | Source |
|---|---|---|
| Lattice commitments | either side can be statistical; cheapest when both are only computational | BaumEtAl2018 |
| Lattice proofs of 2022, used for credentials | computational (Module-LWE) | LyubashevskyEtAl2022 |
| First lattice credentials, 2023 | anonymous if those proofs are zero-knowledge, so computational **[inference]** | JeudyEtAl2023 |
| VOLE in the head | computational: as good as a pseudorandom generator | BaumEtAl2023 |
| Lattice blind signature, 2020 | perfect, if the signer's keys are honestly made; "mostly of theoretical interest" | HauckEtAl2020 |

**Can a discrete-log system protect recordings better than a post-quantum one?** Yes, in a
limited sense, and as our comparison of the sources, not as something they state
**[inference]**. A recorded BBS proof stays anonymous even if every assumption about discrete
logarithms falls. A recorded showing from the 2023 lattice system stays anonymous only as
long as Module-LWE holds. Three limits:
- It concerns the bare BBS proof, not the additions in C1.
- Against VOLE in the head there is hardly any difference in practice: both then rest on a
  pseudorandom generator (C1, randomness).
- It is not a law of nature. Post-quantum systems can hide statistically, at a cost. Lead with
  HauckEtAl2020. An earlier lattice scheme claims statistical blindness [Rueckert2010], but its
  proof of unforgeability has a "subtle flaw" [HauckEtAl2020, Sec. 1], so do not use it as a
  model. BootleEtAl2020 also hides statistically, but its soundness rests on discrete
  logarithms.

So "post-quantum" is not automatically "more private". Ask of each system which side it is on.
For the systems of ArgoEtAl2024, Feneuil2026 and the STARK in the table above, we have not
read which kind of hiding they have.

## C6 Practice and standards (`app:ac-practice`)

**Wording.** BBS and Privacy Pass have unconditional privacy now and leave post-quantum
unforgeability for later. That is not true of all practice: the European wallet starts without
zero-knowledge proofs, and a redesign proposed for Signal must first replace the parts that can
be attacked from recordings.

- **EU wallet.** The Commission's own specification says that no zero-knowledge approach is
  yet "fully suitable or mature enough" (May 2025, reissued January 2026) [EUTS4]. The wallet
  relies on batches of single-use credentials, which the issuer can trace
  [Lehmann2026Translation, October 2026]. Sixteen cryptographers criticised this in 2024 and
  proposed BBS-type credentials, with the argument of unconditional privacy [BaumEtAl2024].
- **IETF/IRTF.** BBS is still a draft (version 16, 15 December 2026) and says itself that it
  is not post-quantum unforgeable but keeps its privacy [IRTFBBS16].
- **Privacy Pass.** Published as RFC 9576 to 9578 in 2024 [RFC9576]. Its developers call it
  unconditionally private, forgeable by a quantum computer, and work on a post-quantum
  successor [Cloudflare2026MOLE].
- **Signal.** Private groups use credentials based on discrete logarithms. A redesign from
  2026, with an author at Signal, moves confidentiality first and authentication later
  [ConnellEtAl2026, abstract]. We found no announcement that it is in use.
- **Sweden.** The state wallet starts in a test environment in December 2026, with a broader
  launch in 2027 [Realtid2026]. In Digg's final report (October 2025) Yubico writes that
  techniques such as BBS will in the end be necessary to meet the privacy requirements
  [Digg2025Planbok]. That is Yubico's view in an annex, not Digg's.

**Do not say.** That the EU wallet or Signal is broken, or that Sweden has chosen a technique.

## For the lectures

**Zero-knowledge lecture, 25 January, 10 minutes.** The students know Schnorr's protocol, and
that is enough.
1. Try first (2 min): *Alice shows her credential with a zero-knowledge proof today, and Eve
   records everything. In 2040 Eve can compute discrete logarithms. What can she do: (a) find
   out that it was Alice, (b) make credentials of her own, (c) both, (d) neither?* The answer
   is (b), and only if somebody still accepts credentials under that issuer key.
2. Tell (4 min): the proof hides whatever Eve can compute; the discrete logarithm only stops
   cheating. Binding is needed until the credential expires, hiding for ever. If they have met
   Pedersen commitments: it is the same choice.
3. Contrast (4 min): Schnorr *identification* shows the public key, so Alice is recognised at
   once. The credential proof never shows the signature. What varies is what the verifier
   sees; the protocol idea is the same. A second contrast if there is time: add a pseudonym
   g^x beside the proof, and Eve in 2040 can link after all [IRTFBBSNym03].

**Quantum lecture, 5 to 10 minutes.** After harvest now, decrypt later.
1. Try first: *We need PQC but want anonymous credentials. Proposal: log in with a PQC key,
   get a discrete-log credential valid for one day, throw the key away. Whose key must be
   short-lived, and when does this stop being safe?*
2. Tell: the issuer's, and the fixed parameters must be considered too; and when a key can be broken within the day. Show minutes against days
   as estimates, with their date, for a primed machine and secp256k1.
3. Then the second question: must the log-in be anonymous? Not for a credential in one's own
   name, but time can give you away.

`\ltnote`: the critical aspect is that security has several properties with different
lifetimes. Keep the system invariant and vary the property (forgery, linking) and the time
of the attack (today, later). The hiding/binding choice is the common thread: keep the
credential invariant and vary only one value that the verifier sees (with and without a
pseudonym).

## Dropped or not verified

- Security claims for U-Prove (which assumptions, how strong blindness): the specification was
  not opened. One source notes only that its blind signature lacked a security proof in 2013.
- The *anonymity* of Pointcheval-Sanders credentials, and of Camenisch-Lysyanskaya 2004 when the
  signature is not shown openly: not settled from the texts, so left out of C1.
- Read in abstract only: DragoneEtAl2026, ArgoEtAl2024, Feneuil2026, FrigoShelat2026,
  ConnellEtAl2026, FikryEtAl2026, EatonStebila2021.
- W3C's and ISO's documents: the ISO page refused automatic access, and W3C's BBS page was
  read only in part. No claim is made about their status.
- Sizes of proofs over ECDSA, and running times on phones: conflicting figures by version.
- Papers to fetch by hand (the ePrint archive stops automatic downloads): 2026/3219,
  2026/2961, 2026/453, 2023/414 (post-quantum Privacy Pass).
- IEEE Xplore (quota spent) and DBLP (stops automatic clients) were not searched.

## How the quotations were checked

All were compared with the source text on 23 December 2026. `scholar prov check --quotes` finds
those from the 23 texts in its cache. HauckEtAl2020 and the quotes added after a review the same
day were compared by script, and are not yet in the cache. It cannot cache web pages, drafts and abstracts, so these
were compared by script with the saved text the same day: IRTFBBS16, IRTFBBSNym03, RFC9576,
EUTS4, Cloudflare2025AC, Cloudflare2026MOLE, Realtid2026, and the seven abstracts listed above.
