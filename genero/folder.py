"""The first outside connection: a folder. No network and no accounts.

Each slip is one file, <folder>/<the target's code>/<route>.json, readable by
its owner only. Whatever takes the files on from there is the deployment's."""
import os
import pathlib

from genero import core


class Folder:
    def __init__(self, root, code):
        self.dir = pathlib.Path(root).expanduser() / code

    def path(self, route):
        return self.dir / f"{route.removeprefix('sha256:')}.json"

    def lookup(self, route):
        return self.path(route).is_file()

    def send(self, route, slip):
        self.dir.mkdir(mode=0o700, parents=True, exist_ok=True)
        part = self.path(route).with_suffix(".part")
        handle = os.open(part, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(handle, "wb") as out:
            out.write(core.canonical(slip) + b"\n")
            out.flush()
            os.fsync(out.fileno())
        os.replace(part, self.path(route))  # whole or not at all
