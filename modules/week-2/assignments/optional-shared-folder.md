---
# GENERATED from ta/labs/shared-folder/shared-folder.nw: do not edit this copy, changes are overwritten. Edit the source and run 'make labs' in the week's directory.
name: 'Optional: Shared folder on a public disk'
regex: '^Optional: Shared folder on a public disk$'
due_at: '2027-03-01T18:00:00Z'
points_possible: 1
assignment_group: ^LAB1$
published: false
grading_type: points
omit_from_final_grade: false
allowed_attempts: -1
peer_reviews: false
automatic_peer_reviews: false
rubric:
- description: 'Part 1: promise, build and test a folder'
  long_description: >-
    The student states what the folder promises, to whom and against whom,
    before writing the program; builds a folder that works for
    honest readers; describes the format so that somebody else could read
    the folder; and predicts, runs and explains the tests.
  points: 0.5
  ratings:
  - description: Pass
    long_description: >-
      The four questions are answered, with a promise of the student's own;
      check.py honest has no complaints; the description of the format is
      enough to write a program that reads the folder; the predictions were
      written before the runs; and at the presentation the student says why
      each promise holds and what each building block is needed for, and
      explains the results of the tests, also where a prediction was wrong.
    points: 0.5
  - description: Fail
    long_description: >-
      A question is not answered, or there is no promise of the student's
      own; or the program doesn't work for honest readers; or the format
      can't be understood from its description; or predictions are missing;
      or the student cannot give the reason for a promise or explain a
      result.
    points: 0
- description: 'Part 2: attack another folder, and judge attacks'
  long_description: >-
    The student plans and carries out attacks on another folder from its
    promises and its disk, judges the attacks on their own folder, and
    explains and defends how their own folder fares against an old disk. No
    points depend on whether an attack works.
  points: 0.5
  ratings:
  - description: Pass
    long_description: >-
      At least three planned attacks, one with something from a private
      file, with predictions; at least one carried out with a program of the
      student's own that changes a disk or uses something from a private
      file, and judged (for the teachers' folder, at the presentation); the
      student explains why each worked or didn't, and what they would change
      in their own folder; an old disk is shown to the readers of their own
      folder, and the student says which reader notices it and which can't,
      with the reason in their own program, and defends what the folder
      should do about it, with its limits.
    points: 0.5
  - description: Fail
    long_description: >-
      Fewer than three planned attacks; or none carried out with a program
      of the student's own; or the student cannot explain an outcome; or
      task 6 is missing.
    points: 0
use_rubric_for_grading: true
modules:
- module: '^Week 2 \('
  position: 17
---
*Overview:*
In this lab you build a shared folder on a disk that everybody can read,
and that is run by somebody you don't trust. You decide what your folder
promises, and with which cryptography it keeps the promises. Then you
attack a fellow student's folder, with only their written promises and
their disk, while they attack yours.

*Learning objectives:*
After this lab, you should be able to:

- state what a system for stored data promises, to whom and against which
  adversary, and what it doesn't promise;
- choose building blocks from a crypto library that keep such promises,
  combine them, and argue what each of them is needed for;
- find out from the description of a system, without its program, how its
  promises could be broken, and try it;
- explain what a test or a failed attack shows about a system, and what it
  doesn't show.

*Prerequisites:*
The lectures on ciphers, on hash functions, on applied hash functions and
on asymmetric cryptography. You need authenticated encryption, digital
signatures and hybrid encryption. Python, unless you choose another
language.

*Reading:*
The lecture notes, and the documentation of the library that you use, for
instance pyca/cryptography on
[authenticated encryption](https://cryptography.io/en/latest/hazmat/primitives/aead/),
[signatures](https://cryptography.io/en/latest/hazmat/primitives/asymmetric/ed25519/)
and
[encryption to a public key](https://cryptography.io/en/latest/hazmat/primitives/hpke/)
(HPKE, which is hybrid encryption as specified in RFC 9180).

## Introduction

This is how you work in the whole lab.

**Set up your AI agent first.** The rules for what an AI may help you
with are under *Use of AI* below.
If you use an AI agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-shared-folder.md)
in your working folder; it tells the agent these rules. From a terminal:

```
url=https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master
curl -f -o AGENTS.md $url/modules/ai-agents/optional-shared-folder.md
```

**Predict first.** Before each run, write down what you expect to see.
Then run it, and explain every difference between your prediction and
the result. A wrong prediction is fine; the explanation is what counts.

**Attack only folders that were made for this lab:** the one that a
fellow student hands over to you, and the teachers' folder. Everything in
them is invented. Never put real files, names or keys in your folder:
you give it away, and it is an exercise, not a product.

**Another student's files come from a stranger,** as far as your computer
knows. Keep them in a directory of their own, and open them only with
`exchange.py`. Never run a program that somebody gives you with them. In the
programs that you write for the attacks, don't use a text from their files
as the name of a file, and don't run it or unpickle it. If something looks
odd, for instance strange characters, a program that you didn't expect or a
run that never ends, stop, keep the files as they are, and show them to a TA.

**Individual work.** You may discuss the lab with others, but do the
work on your own. Don't show your program to the student whose folder
you exchange with before both of you have done task 6.

## The situation

Alice shares a folder with some readers. She can publish a new version of
the folder at any time, and she chooses the readers of each version. She
keeps the folder on a disk that works like a public network for files:

- An **object** is some bytes. It is stored at its *address*, the SHA-256
  hash of the bytes. Whoever knows the address can ask for the object.
- A **name** is a string with some bytes that can be replaced. That is how
  readers find something that changes.

Everybody can read all objects and names, and store new ones. **Mallory**
runs the disk:

- She keeps everything that has ever been on it, also what was replaced.
- She decides what the disk answers. She can change, replace or remove
  objects and names, and show different things to different people.
- She has an account like everybody else, with keys and folders of her own.
- When Alice removes the reader **Bob**, he gives Mallory his private keys
  and everything that he has read.

Mallory can't read or change what is on the computers of Alice and of the
readers who are left, **Carol** and later **Dan**. All of them have given
each other their public keys in person, so these are the right ones.
Mallory can always refuse to answer, and your folder can't prevent that.

When Alice publishes, she names the readers but not herself. Whether she
can read her own folder from the disk is your decision.

## What you get

Download the files to your working folder:

```
url=https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master
lab=$url/modules/week-2/folder-lab
curl -f -O \
  "$lab/{PROMISES.md,folder.py,disk.py,check.py,exchange.py,reserve.json}"
```

- `folder.py` is the program that you finish. You write three functions:
  `create` makes a person's keys, `publish` makes a new version of a
  folder, and `read` gives a reader the files, or refuses.
- `disk.py` is the disk, kept in one JSON file.
- `PROMISES.md` is a template for what you write.
- `check.py` tries your program, and `exchange.py` is for part 2.
  `reserve.json` is the teachers' folder, encrypted.

The programs need Python 3.10 or later. Use a maintained crypto library,
and don't implement a cipher, a hash function or a signature yourself. The
examples in the documentation of
[pyca/cryptography](https://cryptography.io/en/latest/) are for its newest
version: install it with `pip install cryptography` in a virtual
environment. HPKE needs version 47 or later.

You may use another language. Then your program must have the same command
line and use the same files as `folder.py`. When it refuses, it ends with an
exit code other than 0, and the last line on standard error is `refused: `
and the reason. Give it to `check.py` and `exchange.py` with
`--program "COMMAND"`.

## Tasks

The first three tasks are part 1, and the other three are part 2. You can
do part 1 alone, but part 2 needs part 1. You can present the parts on
different occasions.

1. **Promise.** Write section 1 of `PROMISES.md` before you write any
   code. Answer these questions about your folder, each with a promise,
   the adversary that it holds against, and the reason why it holds:

   - *Secrecy:* who can read the files, and who can see the files' names?
   - *Origin:* a reader has got some files from your program. What does
     the reader know about where they come from?
   - *Order:* Alice has published several versions. What does a reader
     know about which one it is?
   - *Removal:* what can Bob, together with Mallory, still read after he
     was removed, and what not?

   Then add **one promise of your own**, about something that the
   questions don't ask for. In a chat system, for comparison, it could be
   "nobody can see when I am online". You may use ideas that you have read
   somewhere, also in this course, but say where, and give the reasons
   yourself. Your own promise should be an idea of your own.

   Keep this first version. If you change a promise later, write down
   what you changed and why.

2. **Build.** Finish `folder.py` so that it keeps your promises. You
   decide what is encrypted, signed and hashed, with which keys, and what
   the objects and names contain. While you work, run

   ```
   python3 check.py honest
   ```

   It plays four versions of a folder with your program, without any
   attack: Bob and Carol read versions 1 and 2, then Alice removes Bob and
   adds Dan. After that, your program may refuse Bob or still give him
   version 2.

   Then write sections 2 and 3 of `PROMISES.md`. Section 2 says what is on
   the disk, so exactly that somebody else could write a program that
   reads your folder: every field, every key and where it comes from, and
   which bytes are signed or encrypted. Section 3 says what everybody can
   see, and what your folder doesn't promise. For each building block that
   you use, say which promise would be broken without it.

   If everybody can read the files' names on your disk, `check.py` asks
   whether your promises say so. That is no complaint: you decide.

3. **Test.** Now the disk becomes dishonest. `check.py` moves, replaces
   and removes whole objects and names, and shows the result to two
   readers: Carol, who has read version 3, and Dan, who is new. Both read
   Alice's folder `plans`. As on a real disk, there are other folders too:
   Alice also has a folder `menu`, and Mallory has a folder that she calls
   `plans`. `check.py` has made all three with your program.

   a. Predict what each of the two readers does when

      - the whole disk is an old one;
      - one object or name has another's content;
      - one bit of an object or a name is changed.

      Then run `python3 check.py`, and explain the results for these three;
      it also tries a few others. The output says which object or name was
      changed and which folder it belongs to, and gives your program's own
      reason when it refuses. *newest* means that the reader got the newest
      version, *late* an older one, but not older than what the reader has
      read before. Why isn't *late* a mistake of your program?

      Words in capital letters are complaints. *CRASHED* means that your
      program stopped with an error instead of refusing, and the last line
      of the error follows. Change your program so that it refuses.

   b. Choose three checks that your `read` makes. Take them away one at a
      time, in a copy of the program: `python3 check.py --program "python3
      folder-b.py"` tries the copy `folder-b.py`. For each, predict what
      `check.py` will say, run it, and explain. If it has no complaints,
      find out why: does another check do the same work, or doesn't
      `check.py` try the attack that this check is for?

4. **Exchange.** Find a fellow student who has done part 1, for example
   in a lab session. You can also be three, in a circle. Run

   ```
   python3 exchange.py hand-over
   ```

   It plays Alice's folder with your program, and makes two files. Give
   away `hand-over.json`: it has your `PROMISES.md`, the disk after each of
   the four versions, all public files, and the private files of Bob and of
   Mallory. The disks have the same three folders as in task 3.

   Don't give away `own.json`, which has the rest, or your program. Keep
   both, with the program as it is now: you need them in task 6, also if you
   have improved your program by then. Open what you got with

   ```
   python3 exchange.py open hand-over.json theirs
   ```

   **If you have no partner,** or don't want to wait for one, show a TA
   your own `hand-over.json` and get the password to the teachers' folder.
   Open it with `python3 exchange.py reserve PASSWORD`. Only the TA has its
   readers. So upload your plan, your predictions and the attack files; when
   you present, you and the TA run the readers on them, and you explain the
   results there.

5. **Attack.** You are Mallory. You have the promises, the four disks and
   the two private files, but not the program.

   a. Read the promises. Before you change anything, write down at least
      three attacks that you would try. For each: which promise it is
      against, what you do, and your prediction of what Carol, who has read
      version 3, and Dan, who is new, will do. At least one attack must use
      something from a private file. You may also try an old disk that you
      haven't changed, but it isn't one of the three: you come back to it
      in task 6.

   b. Carry out the attacks that you believe in most, at least one and at
      most five. For at least one of them, write a program of your own that
      changes a disk or uses something from a private file; `disk.py` reads
      and writes the disks. If your program prints something from the other
      student's files, print it with `printable(...)` from `disk.py`: a text
      can have characters that your terminal obeys. Success is that a
      reader accepts something that the promises say they won't, or that you
      can read something that the promises say Bob can't. For each attack
      run

      ```
      python3 exchange.py attack DISK.json "WHAT WILL HAPPEN"
      ```

      and give `attack.json` to the folder's owner. Rename the file, since
      the next attack writes over it. If you have read something secret,
      write it in the text as the proof. If the readers should look at
      another folder than Alice's `plans`, name its owner and the folder
      after the text.

   c. The owner tells you what happened (for the teachers' folder: at the
      presentation). Explain why each attack worked, or which sentence in
      the promises stopped it. An attack that fails can be as interesting
      as one that works.

   If none of your attacks worked, you may ask a TA for the password to the
   teachers' folder too, and try there. You don't need it to pass.

6. **Judge, and look for the limit.** First look back at the attacks on
   your folder, and then defend it against an old disk.

   a. Run your own readers on each attack that you got:

      ```
      python3 exchange.py judge attack.json
      ```

      Send the output to the attacker. For each attack, say whether it
      broke a promise, and what stopped it otherwise. What do you change in
      your folder or in your promises now? Change a copy of the program,
      run `check.py` on it, and judge with the program that you handed
      over. If nobody has attacked your folder, attack it yourself, with
      what you learned in task 5.

   b. Mallory can keep the disk as it was, and show it again later. Explain
      what your own folder does then. Open your own `hand-over.json`, make
      an attack file from each of the old disks as in task 5, and let
      `exchange.py` judge them. It shows each disk to Carol, who has read
      version 3, and to Dan, who is new. Which of them notices that the disk
      is old, on which of the disks, and which line of your program is the
      reason? Who can't notice it, and why doesn't anything that your
      program checks help?

      Then decide what your folder should do about it: nothing, a date in
      the record, or something else. Defend it for Alice, who publishes when
      something has changed, and who is sometimes away for weeks. Say what
      changes in your format and in what `read` does, who gets a new duty,
      and what Mallory can still do, and for how long. If you change nothing,
      say what you promise instead. You don't have to write the code.

## What to upload

For part 1, a PDF and a zip file. The PDF has your promises as they were
before you wrote the program, the final `PROMISES.md`, and for task 3 your
predictions, the results and your explanations. The zip file has your
`folder.py`.

For part 2, a PDF with your planned attacks and predictions, what the
owner's readers did, and your explanations; then the attacks on your own
folder and what you concluded; then your answer to task 6(b). Add a zip file
with the programs that you wrote for the attacks, and the file of each
attack. Say whose folder you attacked. If it was the teachers' folder, leave
out what its readers did, and your explanations of it: that comes at the
presentation.

In both parts, say which help you got from AI, or that you got none. During
the presentation you should be able to run your programs, since the TA may
ask you to.

**To pass part 1:** the first three tasks are done. Your folder does what
`check.py honest` asks for; your promises answer the four questions and have
one promise of your own; your description of the format is enough to write a
program that reads the folder; and the predictions were written before the
runs. When you present, you run your program, say why each promise holds and
what each building block is needed for, and explain the results of the tests.

**To pass part 2:** the last three tasks are done. You have planned at least
three attacks, one of them with something from a private file, and carried
out at least one with a program of your own that changes a disk or uses
something from a private file. When you present, you explain why each attack
worked or didn't, and what you would change in your own folder. You also defend
your answer to task 6(b): which reader notices an old disk and which can't,
where in your program the reason is, and what your folder should do about it.
You don't need an attack that works, and you lose nothing if somebody breaks
your folder.

**Points:** 0.5 points for part 1 and 0.5 points for part 2.

**Deadline:** the deadline is recommended, not enforced. You can also
present or submit later, at the latest in Lab Week in June.

**Use of AI:** The purpose is that you decide and argue what your folder
promises and how it keeps the promises, and that you find the attacks
yourself. The promises, the three functions in `folder.py`, the
description of the format, the predictions, the attacks and the
explanations must be your own, not written by AI or by someone else, and AI
code completion (such as Copilot) must be turned off for them.

**An exception from the general rule:** in other assignments you may show an
AI your own work and ask it where to look. Here you may not show it your
folder: not the promises, the program, the format or the disk, and not
another student's either. Finding the weaknesses is the task, and an AI that
says where to look has done it for you.

You may ask an AI to explain the lectures and the course's other material, but
not to apply it to your folder. You may ask about the library's interface,
about Python and JSON, and about the building blocks in general, such as what
a signature or an authenticated cipher does. If you are stuck, you may ask an
AI for a hint, as you would ask a TA, but without showing it your folder. Say
in what you upload which help you got from AI. At the presentation you explain
and run your solution without AI. See [Use of
generative AI]($WIKI_REFERENCE$/pages/use-of-generative-ai).
If you use an AI agent, save
[AGENTS.md](https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master/modules/ai-agents/optional-shared-folder.md)
in your working folder; it tells the agent these rules. From a terminal:

```
url=https://raw.githubusercontent.com/OpenSecEd/appliedcrypto/master
curl -f -o AGENTS.md $url/modules/ai-agents/optional-shared-folder.md
```
