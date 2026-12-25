---
name: 'Optional: Key derivation and TLS'
regex: ^Optional:\ Key\ derivation\ and\ TLS$
due_at: '2027-03-01T18:00:00Z'
points_possible: 1.5
assignment_group: ^LAB1$
published: false
grading_type: points
omit_from_final_grade: false
allowed_attempts: -1
peer_reviews: false
automatic_peer_reviews: false
modules:
- module: '^Week 5 \('
  position: 8
rubric:
- description: 'Part 1: Key derivation with HKDF'
  long_description: All tasks of part 1 are done, the report answers the
    questions of part 1 with few mistakes, and the student can run and
    explain the code.
  ratings:
  - {description: Pass, points: 0.5}
  - {description: Not yet, points: 0}
- description: 'Part 2: TLS 1.3 with mutual authentication'
  long_description: All tasks of part 2 are done, the report answers the
    questions of part 2 with few mistakes, and the student can run and
    explain the code.
  ratings:
  - {description: Pass, points: 0.5}
  - {description: Not yet, points: 0}
- description: 'Part 3: The TLS record keys'
  long_description: All tasks of part 3 are done, the report answers the
    questions of part 3 with few mistakes, and the student can run and
    explain the code.
  ratings:
  - {description: Pass, points: 0.5}
  - {description: Not yet, points: 0}
---
A client and a server must agree on keys before they can talk securely.
In part 1 you do this yourself: you derive the keys from one shared
secret with a key derivation function (KDF). In part 2 you let TLS 1.3
do it, with a certificate on each side. In part 3 you check that TLS
derives its keys the way you did.

**Three parts, 0.5 points each.** Each part is graded on its own, so
you get 0.5 points for each part that you pass. Do them in order: a
later part builds on your code from the earlier ones.

**Everything runs on your own computer,** on 127.0.0.1. Nothing may
contact other computers: let the server and the proxy listen on
127.0.0.1 only, and don't add your CA to your system's trusted
certificates.

**Any programming language** is fine, if it has maintained libraries
for HKDF, AES-GCM, certificates and TLS 1.3. The names below are those
of Python, with the libraries `cryptography` and `ssl`.

**Work on your own.** You may discuss with others, but you should do
the work on your own.

## Part 1: keys from one shared secret

The client and the server share a random 32-byte secret, in a file that
both read. When the client connects, each side sends a random 16-byte
nonce in the clear. Then they send messages encrypted with AES-GCM. Each
side counts the messages it sends, and that counter (from 0, as 12
bytes) is the AES-GCM nonce. The server answers every message, for
example with `OK` and the message.

Write the client and the server so that they can make their keys in
three ways:

- **raw:** the shared secret is the key, in both directions.
- **session:** one key from HKDF, with the shared secret as input key
  material, the two nonces as salt, and a fixed `info` label.
- **directional:** two keys from HKDF as in *session*, with different
  `info` labels: one key from client to server, one from server to
  client.

Use the library's HKDF (RFC 5869), in Python `HKDF` in
`cryptography.hazmat.primitives.kdf.hkdf`. Don't implement it yourself.

Then write a proxy that sits between the client and the server, as an
attacker on the network. It doesn't know the secret. It can

1. forward and record all messages of a session,
2. **reflect:** send the client's first encrypted message back to the
   client, as if it were the server's answer,
3. **replay:** connect to the server later and send the client's
   recorded messages from an old session.

Run the reflection and the replay against each of the three ways. Also
look in your recordings for two ciphertexts made with the same key and
nonce: XOR them with each other and with a plaintext that you know.
`AESGCM.encrypt` returns the ciphertext with a 16-byte tag at the end;
leave the tag out of the XOR.

**Questions for part 1:**

1. Make a table with the attacks (reflection, replay, the same key and
   nonce twice) against the three ways. For each cell, say whether the
   attack works and why, from how the keys are made.
2. In the directional way, which inputs to HKDF are secret and which
   are public? Why does the salt contain a nonce from each side, and
   not only the client's?
3. The protocol design lectures call a derivation with a new nonce
   *vertical*, and several keys from one key with different labels
   *horizontal*. Which of your derivations are vertical and which are
   horizontal?

## Part 2: TLS 1.3 with mutual authentication

Now the client and the server have no shared secret. They use TLS 1.3
with mutual authentication instead: both have a certificate. Use the
client and the server from part 1, with TLS in place of your own
encryption.

1. Make a CA, and a server certificate for the host name `localhost`
   (in the subject alternative name) and a client certificate, both
   signed by your CA. Also make a second CA and a client certificate
   signed by it. You may use the `openssl` command or a library, in
   Python `cryptography.x509`.
2. Let the server require a client certificate from your CA (in Python
   `ssl.CERT_REQUIRED`). Let the client check the server's certificate
   and host name (`ssl.PROTOCOL_TLS_CLIENT` does both). Allow only
   TLS 1.3.
3. Change one thing at a time: everything correct; the client has no
   certificate; the client has the certificate from the second CA; the
   client asks for another host name than `localhost` (it still
   connects to 127.0.0.1, but gives for example `other.localhost` as
   `server_hostname`). For each case, note where it fails (client or
   server, in the handshake or later) and the error message.
4. Let the server accept clients without a certificate (in Python
   `ssl.CERT_OPTIONAL`) and try the two client certificate cases again.

**Questions for part 2:**

4. Make a table of the cases in steps 3 and 4. In which cases did one
   side finish its handshake while the other side failed? Why? What
   does the change in step 4 do, and when would you use it?
5. There is no shared secret file in this part. What took its place, to
   agree on keys and to know who is on the other side?

## Part 3: the TLS record keys

Now you check that TLS 1.3 derives its keys as you did in part 1. You
need the TLS programs from part 2 and the proxy from part 1, changed so
that it forwards and records the bytes between the TLS client and
server.

1. Let the client write its TLS secrets to a key log file (in Python
   `SSLContext.keylog_filename`), and let your proxy record the TLS
   records.
2. Compute the client's key and IV from its application traffic secret
   with your own HKDF-Expand-Label, built on the library's HKDF-Expand
   (in Python `HKDFExpand`; RFC 8446, sections 7.1 and 7.3).
3. Decrypt the record that carries the client's message. Every
   encrypted record has the same outer type, `application_data`
   (section 5.2), so you need to find out which one it is. Sections 5.2
   and 5.3 say how to make the nonce and the associated data.
4. Try your reflection against TLS: let the proxy send the record that
   carries the client's message back to the client.

**Questions for part 3:**

6. Find vertical and horizontal derivations in the TLS 1.3 key schedule
   (RFC 8446, section 7.1): which labels give the two directions
   different keys, and what makes the keys new for each connection?
   Compare with your derivations in part 1.
7. What did you need, besides the secret, to decrypt the record in
   step 3? Did your reflection work against TLS? Why?
8. TLS 1.3 does not use the (EC)DHE shared secret directly as a key.
   Where does it enter the key schedule, and why not use it directly
   (RFC 5869, section 3.3)?

## To pass

**Each part (0.5 points):** your code does all the tasks of the part,
and your report (pdf) answers the questions of the part with few
mistakes. Upload the code as a zip, and the report. Then present to a
TA: run your code for the part and explain the results. You may submit
and present one part at a time.

**Deadline:** the deadline is recommended, not enforced. You can also
present or submit later, at the latest in Lab Week in June.

**Use of AI:** The purpose is that you derive the keys, carry out the
attacks, set up TLS with mutual authentication, decrypt the record and
explain the results. That code and the report must be your own, not
written by AI. You may let an AI write general helpers that are not
themselves part of the purpose, such as sending and receiving messages
over a socket, reading command-line arguments, or a proxy that only
forwards and records. If you are stuck, you may ask an AI for a hint, as
you would ask a TA. See [Use of generative
AI]($WIKI_REFERENCE$/pages/use-of-generative-ai). If you use an AI
agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-kdf-tls.md)
for this assignment in your working folder; it tells the agent these
rules. From a terminal:

```
curl -o AGENTS.md https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-kdf-tls.md
```
