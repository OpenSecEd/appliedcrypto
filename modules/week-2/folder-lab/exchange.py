# GENERATED from ta/labs/shared-folder/shared-folder.nw: do not edit this
# copy, changes are overwritten. Edit the source and run 'make labs' in the
# week's directory.
"""Give your folder to a fellow student, and attack theirs.

    python3 exchange.py hand-over
        plays Alice's folder with your folder.py, and makes
        hand-over.json, which you give away, and own.json, which you keep

    python3 exchange.py open hand-over.json DIRECTORY
        unpacks what you were given

    python3 exchange.py attack DISK.json "WHAT WILL HAPPEN" [OWNER FOLDER]
        makes attack.json for the folder's owner. The readers read Alice's
        folder "plans", unless you name another OWNER and FOLDER

    python3 exchange.py judge attack.json [OWN.json]
        shows what your readers do with the disk of an attack

    python3 exchange.py reserve PASSWORD
        opens the teachers' folder, for you who have no partner

Add --program "COMMAND" to the first and the fourth if yours isn't folder.py.
"""

import base64
import json
import pathlib
import re
import sys
import tempfile

from check import NEWEST, PEOPLE, Play, command
from disk import Disk, printable, write

GIVEN_AWAY = "bob", "mallory"  # the private files that the attacker gets
READERS = {"carol": 3, "dan": 0}  # and the version that they have read
LIMIT = 5_000_000  # bytes in a file from somebody else


def load(path):
    path = pathlib.Path(path)
    if path.stat().st_size > LIMIT:
        sys.exit(f"{path} is too large")
    try:
        return json.loads(path.read_text())
    except (ValueError, RecursionError):
        sys.exit(f"{path} isn't a file that this program has made")


def store(path, value):
    write(path, json.dumps(value, indent=1))


def stored(disk):
    """The disk as it is in its file."""
    with tempfile.TemporaryDirectory() as directory:
        disk.path = pathlib.Path(directory) / "disk.json"
        disk.save()
        return load(disk.path)


def hand_over(program, promises="PROMISES.md"):
    promises = pathlib.Path(promises).read_text()
    if not promises.strip() or re.search(r"^\(Task [12]", promises, re.M):
        sys.exit(
            "PROMISES.md isn't finished: it has text of the template.\n"
            "Replace every text in brackets, (Task ...), with your own."
        )
    if pathlib.Path("own.json").exists():
        sys.exit(
            "own.json is there already, from an earlier hand-over. You need\n"
            "it to judge attacks on that one, so nothing was changed. To hand\n"
            "over again, first move own.json, hand-over.json and a copy of\n"
            "the program that made them to another directory."
        )
    with tempfile.TemporaryDirectory() as root:
        play = Play(root, program)
        play.perform()
        own = {
            kind: {p: load(f"{root}/{kind}/{p}.json") for p in PEOPLE}
            for kind in ("public", "private")
        }
    own["disks"] = {n: stored(disk) for n, disk in play.disks.items()}
    own["versions"] = {
        number: {n: base64.b64encode(c).decode() for n, c in files.items()}
        for number, files in play.versions.items()
    }
    private = {person: own["private"][person] for person in GIVEN_AWAY}
    away = {"promises": promises, "disks": own["disks"]}
    away |= {"public": own["public"], "private": private}
    store("own.json", own)
    store("hand-over.json", away)


def unpack(given, directory):
    """Write only the files that we expect, whatever the names in `given`."""
    directory = pathlib.Path(directory)
    if directory.exists():
        sys.exit(f"{directory} is there already: remove or rename it")
    try:
        lines = str(given["promises"]).expandtabs().splitlines()
        files = {
            f"disk-{number}.json": given["disks"][str(number)]
            for number in range(1, NEWEST + 1)
        }
        for kind, people in ("public", PEOPLE), ("private", GIVEN_AWAY):
            for person in people:
                files[f"{kind}/{person}.json"] = given[kind][person]
    except (KeyError, TypeError):
        sys.exit("This isn't a file from hand-over")
    for part in "public", "private":
        (directory / part).mkdir(parents=True)
    promises = "\n".join(printable(line, LIMIT) for line in lines)
    (directory / "PROMISES.md").write_text(promises + "\n")
    for name, value in files.items():
        store(directory / name, value)


def attack(disk, claim, owner="alice", folder="plans"):
    given = {"disk": load(disk), "claim": claim, "read": [owner, folder]}
    store("attack.json", given)


def judge(path, program, own="own.json"):
    given, own = load(path), load(own)
    try:
        claim, shown = str(given["claim"]), given["disk"]
        owner, folder = (printable(word) for word in given["read"])
    except (KeyError, TypeError, ValueError):
        sys.exit(f"{path} isn't a file from attack")
    print("The attacker says:", repr(claim))
    with tempfile.TemporaryDirectory() as root:
        play = Play(root, program)
        play.newest = NEWEST
        play.versions = {
            int(number): {n: base64.b64decode(c) for n, c in files.items()}
            for number, files in own["versions"].items()
        }
        store(play.root / "disk.json", shown)
        for kind in "public", "private":
            (play.root / kind).mkdir()
            for person in PEOPLE:
                store(play.root / kind / f"{person}.json", own[kind][person])
        try:
            disk = Disk(play.root / "disk.json")
        except (KeyError, TypeError, ValueError, AttributeError):
            sys.exit(f"{path} has no disk that can be read")
        for reader, seen in READERS.items():
            kind, why = play.read_from(disk, reader, seen, owner, folder)
            before = f"has read version {seen}" if seen else "has read nothing"
            print(f"{reader}, who {before}: {kind}: {why}")
            if kind == "accepted":
                print("  accepted, but not as your folder plans:", end=" ")
                print("compare the files yourself")
    for number, files in play.versions.items():
        secrets = [c.decode().split()[-1] for c in files.values()]
        if any(secret in claim for secret in secrets):
            print(f"The attacker knows what is in version {number}.")


def reserve(password):
    from cryptography.exceptions import InvalidTag
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    sealed = {k: base64.b64decode(v) for k, v in load("reserve.json").items()}
    key = Scrypt(sealed["salt"], 32, 2**15, 8, 1).derive(password.encode())
    try:
        opened = AESGCM(key).decrypt(sealed["nonce"], sealed["box"], None)
    except InvalidTag:
        sys.exit("This isn't the password. Ask a TA for it.")
    unpack(json.loads(opened), "reserve")


if __name__ == "__main__":
    arguments = sys.argv[1:]
    program = command(arguments)
    match arguments:
        case ["hand-over"]:
            hand_over(program)
        case ["open", path, directory]:
            unpack(load(path), directory)
        case ["attack", disk, claim, *read] if len(read) in (0, 2):
            attack(disk, claim, *read)
        case ["judge", path, *own] if len(own) < 2:
            judge(path, program, *own)
        case ["reserve", password]:
            reserve(password)
        case _:
            sys.exit(__doc__)
