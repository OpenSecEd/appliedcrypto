---
title: 'Lecture 15/2: Real-world crypto, part II (Daniel) on ZOOM+CAMPUS'
regex: ^Lecture\ 15/2:\ Real\-world\ crypto,\ part\ II\ \(Daniel\)\ on\ ZOOM\+CAMPUS$
published: true
front_page: false
editing_roles: teachers
modules:
- module: '^Week 6 \('
  position: 1
---
We will continue our design of the postbox system. We'll connect back to
what Mats has talked about during the protocol design lecture series and
revise the designs and what to consider. We build on your first postbox
designs from Week 4.

For your sub-protocols in the design, think about:

- Parties and trust assumptions
- Attacker model and what is in/out of scope
- Security properties (what is protected from whom)
- Message flow (who sends what to whom, in what order)
- Cryptographic material (keys, certificates, identifiers)
- Key lifecycle and recovery (lost device/keys, compromise, key
  rotation)
- Metadata exposure (what the service learns vs what outsiders learn)

We take one design of the postbox and write it down message by message:
how does Alice log in, and what can an adversary do with the messages?
Then we take away the company that runs it, and construct the same
postbox on a disk that everybody can read.

- [Slides](https://people.kth.se/~dbosk/tilkry/postbox-protocol-slides.pdf)
- [Lecture notes](https://people.kth.se/~dbosk/tilkry/postbox-protocol-notes.pdf),
  which can be read on their own, and have the answers to the exercises
