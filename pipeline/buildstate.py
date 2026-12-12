"""Has the site's code changed since the last build? Lets the robot rebuild after a code change,
not only when Pinterest has something new."""
import glob, hashlib, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCES = ("pipeline/*.py", "pipeline/*.json", "template/*")


def code_hash(root=ROOT):
    h = hashlib.sha1()
    for pattern in SOURCES:
        for path in sorted(glob.glob(os.path.join(root, pattern))):
            h.update(os.path.basename(path).encode())
            with open(path, "rb") as f:
                h.update(f.read().replace(b"\r\n", b"\n"))
    return h.hexdigest()


def changed(root=ROOT):
    path = os.path.join(root, "data", "build_code.txt")
    if not os.path.exists(path):
        return True
    with open(path) as f:
        return f.read().strip() != code_hash(root)


def save(root=ROOT):
    with open(os.path.join(root, "data", "build_code.txt"), "w", newline="\n") as f:
        f.write(code_hash(root) + "\n")
