# GENERATED from ta/labs/shared-folder/shared-folder.nw: do not edit this
# copy, changes are overwritten. Edit the source and run 'make labs' in the
# week's directory.
"""The disk of the shared folder lab: a stand-in for a network like IPFS.

A disk holds objects and names, and everybody can read all of them.

* An object is stored at its address: the SHA-256 hash of its content.
* A name is a string that you choose. Its content can be replaced.

The disk is one JSON file. Whoever runs it decides what you get: this class
returns what the file says, and checks nothing.
"""

import base64
import contextlib
import hashlib
import json
import os
import pathlib
import sys


class Missing(Exception):
    """The disk doesn't have what you asked for."""


def printable(text, most=300):
    """`text` without control characters, and not too long.

    What comes from the disk may be chosen by somebody else. Some characters
    make a terminal do things, for instance clear what it shows.
    """
    text = "".join(c if c.isprintable() else "?" for c in str(text))
    return text if len(text) <= most else text[:most] + "..."


def write(path, text):
    """Write all of `text` to the file, or leave the file as it was.

    When this function returns, the file is on the storage, and not only in
    the computer's memory, as far as the operating system can say.
    """
    path = pathlib.Path(path)
    own = f"{os.getpid()}-{os.urandom(4).hex()}"  # others may write it too
    draft = path.with_name(f"{path.name}.{own}.tmp")
    try:
        with open(draft, "w") as file:
            file.write(text)
            file.flush()
            sync(file.fileno())
        os.replace(draft, path)
    finally:
        draft.unlink(missing_ok=True)
    with contextlib.suppress(OSError):  # some systems can't do this
        directory = os.open(path.parent, os.O_RDONLY)
        try:
            sync(directory)
        finally:
            os.close(directory)


def sync(number):
    """Send the open file with this number to the storage."""
    os.fsync(number)
    if sys.platform == "darwin":  # here fsync may leave it in the drive
        import fcntl

        with contextlib.suppress(OSError):
            fcntl.fcntl(number, fcntl.F_FULLFSYNC)


class Disk:
    """A disk that is kept in the JSON file `path`."""

    def __init__(self, path):
        self.path = pathlib.Path(path)
        self.objects, self.names = {}, {}
        if self.path.exists():
            stored = json.loads(self.path.read_text())
            for part in "objects", "names":
                for where, content in stored[part].items():
                    getattr(self, part)[where] = base64.b64decode(content)

    def save(self):
        """Write the disk to its file."""
        stored = {
            part: {
                where: base64.b64encode(content).decode()
                for where, content in getattr(self, part).items()
            }
            for part in ("objects", "names")
        }
        write(self.path, json.dumps(stored, indent=1))

    def put(self, content):
        """Store the bytes `content` as an object, and return its address."""
        address = hashlib.sha256(content).hexdigest()
        self.objects[address] = content
        return address

    def get(self, address):
        """Return what the disk answers when you ask for `address`."""
        if address not in self.objects:
            raise Missing(f"no object {address}")
        return self.objects[address]

    def set_name(self, name, content):
        """Let `name` have the bytes `content`. Anybody can do this."""
        self.names[name] = content

    def look_up(self, name):
        """Return what the disk answers when you ask for `name`."""
        if name not in self.names:
            raise Missing(f"no name {name}")
        return self.names[name]
