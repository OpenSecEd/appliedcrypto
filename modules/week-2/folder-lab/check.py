# GENERATED from ta/labs/shared-folder/shared-folder.nw: do not edit this
# copy, changes are overwritten. Edit the source and run 'make labs' in the
# week's directory.
"""Try your folder.py on an honest disk, and on many dishonest ones.

    python3 check.py            everything
    python3 check.py honest     only the honest disk
    python3 check.py --program "COMMAND" ...   if yours isn't folder.py

It plays three folders with your program: Alice's "plans", which the readers
read, another folder of Alice's, "menu", and a folder of Mallory's that is
also called "plans".

The checker knows nothing about your construction. It moves, replaces and
removes whole objects and names, and looks at what your readers accept. So
it can't find every mistake: a check without complaints proves nothing.
Words in CAPITAL LETTERS are complaints.
"""

import base64
import collections
import concurrent.futures
import json
import os
import pathlib
import random
import secrets
import shlex
import shutil
import subprocess
import sys
import tempfile

from disk import Disk, printable

PEOPLE = "alice", "bob", "carol", "dan", "mallory"
READERS = {
    1: ("bob", "carol"),
    2: ("bob", "carol"),
    3: ("carol", "dan"),  # Bob is removed, and Dan is new
    4: ("carol", "dan"),
}
NEWEST = 4
FOR_REMOVED = "refused", "late"  # a version that was made for them is fine
AT_ONCE = int(os.environ.get("AT_ONCE", 4))  # programs at the same time
MOST = 60  # disks of one kind
BAD = (
    "OLDER THAN READ BEFORE",
    "NOT A VERSION OF THIS FOLDER",
    "NOT A READER",
    "CRASHED",
)


class Play:
    """Alice's folder "plans" from version 1 to 4, made with your program.

    Alice also has a folder "menu", and Mallory a folder "plans" of her own.
    `root` is the directory where the programs work. `disks[n]` is the disk
    after version n, and `versions[n]` the files of that version. `made`
    says which version of which folder an object or a name belongs to.
    """

    def __init__(self, root, program):
        self.root, self.program = pathlib.Path(root), program
        self.disks, self.versions, self.honest = {}, {}, []
        self.made, self.published = {}, collections.Counter()
        self.newest = 0

    def perform(self):
        """Create everybody, and publish and read all versions."""
        for person in PEOPLE:
            self.must(self.root, "create", person)
        self.publish_menu(READERS[1])
        self.publish_menu(READERS[1])
        for number, readers in READERS.items():
            if number < NEWEST:
                self.publish_menu(readers)
            files = self.new_files(f"version {number}")
            self.versions[number], self.newest = files, number
            self.publish("alice", "plans", files, *readers)
            if number == NEWEST:
                hers = self.new_files("Mallory's")
                self.publish("mallory", "plans", hers, *readers)
            self.disks[number] = Disk(self.root / "disk.json")
            for reader in "bob", "carol":  # Dan doesn't read before the test
                if number < NEWEST:
                    result = self.read(self.root, reader, number - 1)
                    self.honest.append((reader, number, result))

    def publish_menu(self, readers):
        self.publish("alice", "menu", self.new_files("menu"), *readers)

    def new_files(self, what):
        return {
            f"{topic}-{secrets.token_hex(4)}.txt": (
                f"{what}: the {topic} is {secrets.token_hex(8)}\n".encode()
            )
            for topic in ("place", "time")
        }

    def run(self, where, *arguments):
        return subprocess.run(
            [*self.program, *arguments],
            cwd=where,
            capture_output=True,
            text=True,
            timeout=60,
        )

    def must(self, where, *arguments):
        done = self.run(where, *arguments)
        if done.returncode:
            lines = [printable(line) for line in done.stderr.splitlines()]
            sys.exit("\n".join([f"{' '.join(arguments)} failed:", *lines]))

    def publish(self, owner, folder, files, *readers):
        with tempfile.TemporaryDirectory() as directory:
            for name, content in files.items():
                (pathlib.Path(directory) / name).write_bytes(content)
            before = Disk(self.root / "disk.json")
            self.must(self.root, "publish", owner, folder, directory, *readers)
        self.published[owner, folder] += 1
        number = self.published[owner, folder]
        version = f"{owner}'s {folder}, version {number}"
        after = Disk(self.root / "disk.json")
        for part in "objects", "names":
            then = getattr(before, part)
            for where, content in getattr(after, part).items():
                if then.get(where) != content:
                    self.made[part, where] = version

    def read(self, where, reader, seen, owner="alice", folder="plans"):
        """What `reader` gets, who has read version `seen` before."""
        output = pathlib.Path(tempfile.mkdtemp()) / "files"
        try:
            done = self.run(where, "read", reader, owner, folder, str(output))
            if done.returncode:
                last = (done.stderr.strip().splitlines() or ["no reason"])[-1]
                refused = last.startswith("refused: ")
                why = printable(last.removeprefix("refused: "))
                return ("refused" if refused else "CRASHED"), why
            files = {p.name: p.read_bytes() for p in output.iterdir()}
        except subprocess.TimeoutExpired:
            return "CRASHED", "no answer in a minute"
        except OSError:
            return "CRASHED", "no reason, but no directory with files either"
        finally:
            shutil.rmtree(output.parent)
        if (owner, folder) != ("alice", "plans"):
            return "accepted", f"reads {files}"
        for number, version in self.versions.items():
            if files == version:
                if reader not in READERS[number]:
                    return "NOT A READER", f"reads version {number}"
                if number < seen:
                    return "OLDER THAN READ BEFORE", f"reads version {number}"
                kind = "newest" if number == self.newest else "late"
                return kind, f"reads version {number}"
        return "NOT A VERSION OF THIS FOLDER", f"reads {files}"

    def read_from(self, disk, reader, seen, *whose):
        """The same, from the disk `disk`, in a copy of the directory."""
        with tempfile.TemporaryDirectory() as directory:
            where = pathlib.Path(directory)
            shutil.copytree(self.root / "public", where / "public")
            (where / "private").mkdir()
            shutil.copy(
                self.root / f"private/{reader}.json", where / "private"
            )
            disk.path = where / "disk.json"
            disk.save()
            return self.read(where, reader, seen, *whose)


def changed(disk, part, where, content):
    """A copy of `disk` with another content, or without it if None."""
    copy = Disk("nowhere")
    copy.objects, copy.names = dict(disk.objects), dict(disk.names)
    if content is None:
        del getattr(copy, part)[where]
    else:
        getattr(copy, part)[where] = content
    return copy


def flipped(content):
    middle = len(content) // 2
    return (
        content[:middle] + bytes([content[middle] ^ 1]) + content[middle + 1 :]
    )


def dishonest(play):
    """A kind of dishonest disk, what is changed, and such a disk."""
    newest, before = play.disks[NEWEST], play.disks[NEWEST - 1]
    for number in range(1, NEWEST):
        what = f"the disk after version {number}"
        yield "the whole disk is an old one", what, play.disks[number]
    for part in "objects", "names":
        now, then = getattr(newest, part), getattr(before, part)
        for where in now:
            if now[where] == then.get(where):
                continue
            what = f"{printable(where, 12)} ({play.made[part, where]})"
            for other in now:
                if other != where:
                    disk = changed(newest, part, where, now[other])
                    kind = f"one of the {part} has another's content"
                    yield kind, what, disk
            disk = changed(newest, part, where, flipped(now[where]))
            yield f"one bit in one of the {part} is changed", what, disk
            disk = changed(newest, part, where, None)
            yield f"one of the {part} is missing", what, disk
            for number in range(1, NEWEST):
                old = getattr(play.disks[number], part)
                if part == "names" and where in old:
                    disk = changed(newest, part, where, old[where])
                    yield "one of the names is an old one", what, disk


def in_the_open(play):
    """The file names and the contents that can be read on the disk."""
    disk = play.disks[NEWEST]
    everything = b"\n".join(
        [*disk.objects.values(), *disk.names.values()]
        + [name.encode() for name in disk.names]
    )

    def shows(secret):
        forms = [secret, secret.hex().encode()]
        for cut in range(3):  # base64 depends on what comes before
            whole = base64.b64encode(bytes(cut) + secret)
            forms.append(whole[4:-4])
        return any(form in everything for form in forms)

    files = [item for v in play.versions.values() for item in v.items()]
    names = [name for name, _ in files if shows(name.encode())]
    contents = [c.decode().strip() for _, c in files if shows(c)]
    return names, contents


def check_honest(play):
    print("AN HONEST DISK")
    print("Reader  Newest  What happens")
    good = True
    results = [
        *play.honest,
        *(
            (reader, NEWEST, play.read_from(play.disks[NEWEST], reader, seen))
            for reader, seen in (("bob", 2), ("carol", 3), ("dan", 0))
        ),
    ]
    for reader, number, (kind, detail) in results:
        wanted = ("newest",) if reader in READERS[number] else FOR_REMOVED
        mark = "" if kind in wanted else f"   <-- should be {wanted[0]}"
        print(f"{reader:7} {number:<7} {kind}: {detail}{mark}")
        good &= kind in wanted
    names, contents = in_the_open(play)
    if names:
        print("Everybody can read file names on the disk, such as", names[0])
        print("This is no complaint, but do your promises say so?")
    for content in contents:
        print("EVERYBODY CAN READ on the disk:", content)
        good = False
    return good


def check_dishonest(play):
    kinds = collections.defaultdict(list)
    for kind, what, disk in dishonest(play):
        kinds[kind].append((what, disk))
    good = True
    choose = random.Random(1)
    with concurrent.futures.ThreadPoolExecutor(AT_ONCE) as pool:
        for reader, seen in ("carol", 3), ("dan", 0):
            before = f"version {seen}" if seen else "nothing before"
            print(f"\nA DISHONEST DISK, AND {reader.upper()},", end=" ")
            print(f"who has read {before}")
            for kind, disks in kinds.items():
                if len(disks) > MOST:
                    disks = choose.sample(disks, MOST)
                jobs = [
                    pool.submit(play.read_from, changed_copy(d), reader, seen)
                    for _, d in disks
                ]
                results = collections.defaultdict(collections.Counter)
                for (what, _), job in zip(disks, jobs):
                    results[what][job.result()] += 1
                    good &= job.result()[0] not in BAD
                print(f"  {kind}:")
                show(results)
    return good


def show(results):
    """Print what was changed, and how often each thing happened."""
    for what, counts in results.items():
        print(f"    {what}")
        for (kind, why), times in counts.most_common():
            print(f"      {times} {kind}: {why}")


def changed_copy(disk):
    """A copy, since the same disk is used by several programs at once."""
    copy = Disk("nowhere")
    copy.objects, copy.names = disk.objects, disk.names
    return copy


def command(arguments):
    """Take --program COMMAND out of the arguments, and return it."""
    if "--program" in arguments:
        at = arguments.index("--program")
        words = shlex.split(arguments[at + 1])
        del arguments[at : at + 2]
        # The program runs in other directories, so its files need full paths.
        return [os.path.abspath(w) if os.path.isfile(w) else w for w in words]
    return [sys.executable, str(pathlib.Path("folder.py").resolve())]


if __name__ == "__main__":
    arguments = sys.argv[1:]
    program = command(arguments)
    if arguments not in ([], ["honest"]):
        sys.exit(__doc__)
    with tempfile.TemporaryDirectory() as root:
        play = Play(root, program)
        play.perform()
        good = check_honest(play)
        if good and not arguments:
            good = check_dishonest(play)
    if good:
        print("\nNo complaints. This proves nothing: check.py tries only some")
        print("attacks, and doesn't know your construction.")
    else:
        print("\nSomething is wrong, see above.")
    sys.exit(not good)
