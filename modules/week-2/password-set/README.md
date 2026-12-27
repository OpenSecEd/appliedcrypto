<!-- GENERATED from ta/labs/password-hashing/password-set/README.md: do not edit this copy, changes are overwritten. Edit the source and run 'make labs' in the week's directory. -->

# The shared set for *Optional: Password hashing*

This directory is the material for the lab *Optional: Password hashing* in
DD2520 Applied Cryptography. It holds

- `unsalted.json` and `salted.json` — two tables of 1000 password hashes;
- `hashes.json` — a list of seven salted password hashes;
- `files/` — files encrypted under password-derived keys (AES-256-GCM);
- `eff_large_wordlist.txt` — the word list the passwords were drawn from.

In the public course repository, all files in this directory are generated
copies: don't edit them there.

The format of each entry, and how to work with the set, are described on the
assignment page. Every byte string is hex; every password is UTF-8 with no
trailing newline.

The set was generated once, from the operating system's randomness, and the
passwords are made up for this lab. It contains no real or leaked
credentials. Use these methods only on this material.

## The word list

`eff_large_wordlist.txt` is the *EFF Large Wordlist for Passphrases* by
Joseph Bonneau (Electronic Frontier Foundation, 2016), 7776 lines of the
form `<dice number><tab><word>`. It is distributed under the Creative
Commons Attribution 4.0 International License (CC BY 4.0). Source:
<https://www.eff.org/dice>.
