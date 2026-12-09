"""Astral Age Sprint entrypoint (Python 3.13, standard library only).

Copies the sheet of stills from this video, keyframes.jpg, to
/output/entry.png and prints that path.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "keyframes.jpg")
    if not os.path.isfile(src):
        raise SystemExit("keyframes.jpg is missing from the repository")
    if os.path.getsize(src) > 1048576:
        raise SystemExit("keyframes.jpg is over the 1 MiB gate cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, out)
    print(out)


if __name__ == "__main__":
    main()
