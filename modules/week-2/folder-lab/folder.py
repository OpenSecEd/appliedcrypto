# GENERATED from ta/labs/shared-folder/shared-folder.nw, which is the
# teachers' source. You may edit your own copy.
"""A shared folder on a public disk.

    python3 folder.py create ME
    python3 folder.py publish ME FOLDER DIRECTORY READER...
    python3 folder.py read ME OWNER FOLDER OUTPUT

Your part is the three functions create, publish and read. The rest of the
file handles files and the command line; you need not change it.

It works in the current directory:

    disk.json         the disk, which everybody can read and change
    public/ME.json    what ME has given to the others in person
    private/ME.json   what only ME's programs can read
    private/ME.lock   empty, keeps two commands of ME apart
"""

import base64
import contextlib
import json
import os
import pathlib
import sys
import time

from disk import Disk, Missing, printable, write


class Refused(Exception):
    """The reader doesn't accept what the disk shows. Say why."""


def text(data):
    """Bytes as text, for JSON."""
    return base64.b64encode(data).decode()


def data(text):
    """The bytes that `text` made into text."""
    return base64.b64decode(text, validate=True)


# YOUR PART


def create(private, public):
    """Make the keys of a new person.

    `private` and `public` are empty dictionaries. What you put in them is
    saved as JSON: `private` for this person only, `public` for everybody.
    """
    raise NotImplementedError


def publish(disk, me, private, public, folder, files, readers):
    """Make `files` the new version of the folder, for `readers`.

    `me` isn't in `readers`: what you can read yourself is your decision.
    `files` is a dictionary from file names to bytes. `public` is a
    dictionary from every person's name to their public dictionary. What
    you change in `private` is saved.
    """
    raise NotImplementedError


def read(disk, me, private, public, owner, folder):
    """Return the files of the folder, as a dictionary like `files` above.

    Raise Refused if you don't accept what the disk shows. What you change
    in `private` is saved, but only if you accept.
    """
    raise NotImplementedError


# FILES AND THE COMMAND LINE


def load(path):
    return json.loads(path.read_text())


def store(path, value):
    path.parent.mkdir(exist_ok=True)
    write(path, json.dumps(value, indent=1))


WAIT = 10  # seconds, if another command of the same person is running


@contextlib.contextmanager
def alone(mine):
    """Let one command at a time use the private file `mine`.

    The file that ends in .lock means nothing by itself. The operating
    system has the lock, and takes it back when the program stops.
    """
    mine.parent.mkdir(exist_ok=True)
    with open(mine.with_suffix(".lock"), "a") as file:
        started, told = time.monotonic(), False
        while True:
            try:
                lock(file)
                break
            except OSError as reason:
                waited = time.monotonic() - started
                if waited >= WAIT:
                    raise Refused(
                        f"can't lock {file.name} ({reason}). Is another"
                        " command of yours running?"
                    )
                if waited >= 1 and not told:
                    told = True
                    print(
                        f"can't lock {file.name} yet, trying for {WAIT} s",
                        file=sys.stderr,
                    )
                time.sleep(0.05)
        yield


def lock(file):
    """Lock the open file, or raise OSError if somebody else has done it."""
    if os.name == "nt":
        import msvcrt

        msvcrt.locking(file.fileno(), msvcrt.LK_NBLCK, 1)
    else:
        import fcntl

        fcntl.flock(file, fcntl.LOCK_EX | fcntl.LOCK_NB)


def main(command, me, *arguments):
    mine = pathlib.Path("private") / f"{me}.json"
    with alone(mine):
        run(command, me, mine, arguments)


def run(command, me, mine, arguments):
    if command == "create":
        if mine.exists():
            raise Refused(f"{mine} is there already, and has your keys")
        private, public = {}, {}
        create(private, public)
        store(pathlib.Path("public") / f"{me}.json", public)
        store(mine, private)
        return
    disk, private = Disk("disk.json"), load(mine)
    public = {p.stem: load(p) for p in pathlib.Path("public").glob("*.json")}
    if command == "publish":
        folder, directory, *readers = arguments
        paths = sorted(pathlib.Path(directory).iterdir())
        files = {path.name: path.read_bytes() for path in paths}
        publish(disk, me, private, public, folder, files, readers)
        store(mine, private)  # first remember, then publish
        disk.save()
    elif command == "read":
        owner, folder, output = arguments
        files = read(disk, me, private, public, owner, folder)
        for name in files:
            if name != pathlib.PurePath(name).name or name in ("", ".."):
                raise Refused(f"the file name {name!r} leaves the folder")
            try:
                (pathlib.Path(output).parent / name).lstat()
            except FileNotFoundError:
                pass
            except (OSError, ValueError):
                raise Refused(f"no file here can have the name {name!r}")
        pathlib.Path(output).mkdir()
        store(mine, private)  # first remember, then hand out the files
        for name, content in files.items():
            (pathlib.Path(output) / name).write_bytes(content)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    try:
        main(*sys.argv[1:])
    except (Refused, Missing) as reason:
        sys.exit(f"refused: {printable(reason)}")
