# main.py — news-image-20261127 entry for account b59 (Trio A, numbers-only).
# Standard library only: this file copies the pre-rendered entry.png (built at
# build time by gen.py with PIL) into MAKEFUN_OUTPUT_DIR/entry.png. It imports
# only os and shutil, writes nothing beside the entry image, never touches the
# output folder itself (no chmod on any directory, no mkstemp, no os.replace),
# and sets mode 0644 on the destination file only so any grader user can read
# it. The copy is verified by size before the program reports success.
import os
import shutil


def _source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def _dest_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, "entry.png")


def main():
    src = _source_path()
    dst = _dest_path()
    if not os.path.isfile(src):
        raise SystemExit("entry.png not found next to main.py: %s" % src)
    parent = os.path.dirname(dst)
    if parent and not os.path.isdir(parent):
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("copied entry.png size mismatch")
    return dst


if __name__ == "__main__":
    print(main())
