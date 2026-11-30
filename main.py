"""Cutest Cat Picture Showdown entry.

Writes one AI-generated picture of a cat to /output/entry.png.

The picture (a fluffy grey-and-white kitten, golden hour, a yellow
butterfly landed on its nose, peeking from behind a sunflower) was
generated in-session with an image model, cropped to a 1024x1024
square and saved as JPEG quality 88 (203,561 bytes, well under the
1 MiB gate). It is stored in this repository as kitten.jpg, a plain
binary asset next to this program; this program just reads those
exact bytes and writes them out again.

Deterministic: the same bytes are written on every run, no network,
no randomness, no environment input. Runs in well under a second.
"""

import hashlib
import os
from pathlib import Path

EXPECTED_SHA256 = "4a3b36464950083ad30cae0c74626f3eece866af5ef82c569d9cb82378c557de"
EXPECTED_BYTES = 203561


def main() -> None:
    image = Path(__file__).with_name("kitten.jpg").read_bytes()
    assert image[:3] == b"\xff\xd8\xff", "not a JPEG image"
    assert len(image) == EXPECTED_BYTES, "unexpected image size: %d" % len(image)
    digest = hashlib.sha256(image).hexdigest()
    assert digest == EXPECTED_SHA256, "unexpected image sha256: %s" % digest
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as fh:
        fh.write(image)
    print("wrote /output/entry.png: %d bytes, sha256 %s" % (len(image), digest))


if __name__ == "__main__":
    main()
