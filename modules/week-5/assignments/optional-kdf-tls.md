---
name: 'Optional: Key derivation and TLS'
regex: ^Optional:\ Key\ derivation\ and\ TLS$
due_at: '2027-03-01T18:00:00Z'
points_possible: 1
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
---
A client and a server must agree on keys before they can talk securely.
In part 1 you do this yourself: you derive the keys from one shared
secret with a key derivation function (KDF). In part 2 you let TLS 1.3
do it, with a certificate on each side. Then you check that TLS derives
its keys the way you did.

**Everything runs on your own computer,** on 127.0.0.1. Nothing may
contact other computers: let the server and the proxy listen on
127.0.0.1 only, and don't add your CA to your system's trusted
certificates. Use Python 3 with the libraries `cryptography`
and `ssl`, or another language with maintained libraries that can do
the same.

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

Use the library's HKDF (RFC 5869), `HKDF` in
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

## Part 2: the same programs over TLS 1.3

Now the client and the server have no shared secret. They use TLS 1.3
with mutual authentication instead: both have a certificate.

1. Make a CA, and a server certificate for the host name `localhost`
   (in the subject alternative name) and a client certificate, both
   signed by your CA. Also make a second CA and a client certificate
   signed by it. You may use the `openssl` command or
   `cryptography.x509`.
2. Let the server require a client certificate from your CA
   (`ssl.CERT_REQUIRED`). Let the client check the server's certificate
   and host name (`ssl.PROTOCOL_TLS_CLIENT` does both). Allow only
   TLS 1.3.
3. Change one thing at a time: everything correct; the client has no
   certificate; the client has the certificate from the second CA; the
   client asks for another host name than `localhost` (it still
   connects to 127.0.0.1, but gives for example `other.localhost` as
   `server_hostname`). For each case,
   note where it fails (client or server, in the handshake or later)
   and the error message. Then let the server accept clients without a
   certificate (`ssl.CERT_OPTIONAL`) and try the two client
   certificate cases again.
4. Let the client write its TLS secrets to a key log file
   (`SSLContext.keylog_filename`), and let your proxy record the TLS
   records. Compute the client's key and IV from its application
   traffic secret with your own HKDF-Expand-Label, built on the
   library's `HKDFExpand` (RFC 8446, sections 7.1 and 7.3). Decrypt the
   record that carries the client's message. Every encrypted record has
   the same outer type, `application_data` (section 5.2), so you need to
   find out which one it is. Sections 5.2 and 5.3 say how to make the
   nonce and the associated data.
5. Try your reflection against TLS: let the proxy send the record that
   carries the client's message back to the client.

## Questions for the report

1. Make a table with the attacks (reflection, replay, the same key and
   nonce twice) against the three ways in part 1. For each cell, say
   whether the attack works and why, from how the keys are made.
2. In the directional way, which inputs to HKDF are secret and which
   are public? Why does the salt contain a nonce from each side, and
   not only the client's?
3. The protocol design lectures call a derivation with a new nonce
   *vertical*, and several keys from one key with different labels
   *horizontal*. Which of your derivations are vertical and which are
   horizontal? Find both kinds in the TLS 1.3 key schedule (RFC 8446,
   section 7.1): which labels give the two directions different keys,
   and what makes the keys new for each connection?
4. Make a table of the cases in part 2, step 3. In which cases did one
   side finish its handshake while the other side failed? Why? What
   does `CERT_OPTIONAL` change, and when would you use it?
5. What did you need, besides the secret, to decrypt the record in
   step 4? Did your reflection work against TLS? Why?
6. TLS 1.3 does not use the (EC)DHE shared secret directly as a key.
   Where does it enter the key schedule, and why not use it directly
   (RFC 5869, section 3.3)?
7. In part 2 there is no shared secret file. What took its place, to
   agree on keys and to know who is on the other side?

**To pass (1 point):** your code does all the tasks of both parts, and
your report (pdf) answers all the questions with few mistakes. Upload
the code as a zip, and the report. Then present to a TA: run the
attacks and the TLS cases, and explain the results.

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
