#!/usr/bin/env python3
"""Makes the image and the sounds of the examples: python3 tools/make_assets.py"""

import math
import struct
import wave
import zlib
from pathlib import Path

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"

# An axolotl looking to the right, with 16x16 pixels. The second frame blinks.
COLORS = {".": (0, 0, 0, 0), "p": (255, 170, 190, 255), "d": (214, 90, 130, 255),
          "k": (40, 30, 50, 255), "w": (255, 240, 245, 255)}
FRAME = """
................
..d..d....d..d..
...d.d....d.d...
.d..dpppppp.d.d.
..ddppppppppdd..
....pppppppppp..
.dddppkppppkpp..
....ppkppppkpp..
..ddpppppppppp..
.d..ppppkkpppp..
.....pppppppp...
...ppppwwwwpp...
.dppppwwwwwwpp..
dpppppwwwwwwpp..
.dd.pp......pp..
....dd......dd..
""".split()
BLINK = [row.replace("k", "p") if y == 6 else row for y, row in enumerate(FRAME)]


def png(path, rows):
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    data = b"".join(b"\0" + b"".join(bytes(COLORS[c]) for c in row) for row in rows)
    header = struct.pack(">IIBBBBB", len(rows[0]), len(rows), 8, 6, 0, 0, 0)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
                     + chunk(b"IDAT", zlib.compress(data, 9)) + chunk(b"IEND", b""))


def wav(path, seconds, frequency):
    """A tone that fades out; `frequency` is a function of the time, from 0 to 1."""
    rate, phase, samples = 22050, 0.0, []
    count = int(rate * seconds)
    for i in range(count):
        t = i / count
        phase += 2 * math.pi * frequency(t) / rate
        samples.append(int(9000 * math.sin(phase) * (1 - t) ** 2))
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(rate)
        out.writeframes(struct.pack(f"<{count}h", *samples))


png(EXAMPLES / "texture/assets/axolotl.png", [a + b for a, b in zip(FRAME, BLINK)])
wav(EXAMPLES / "sound/assets/coin.wav", 0.4, lambda t: 988 if t < 0.2 else 1319)
wav(EXAMPLES / "sound/assets/jump.wav", 0.3, lambda t: 250 + 500 * t)
wav(EXAMPLES / "pong/assets/hit.wav", 0.08, lambda t: 440)
wav(EXAMPLES / "pong/assets/score.wav", 0.4, lambda t: 330 - 150 * t)
