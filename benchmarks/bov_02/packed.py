"""BOVPACK1: lossless, little-endian, sign-packed transport for symmetric F32 GGUF."""
import argparse
import struct
from contextlib import contextmanager
from pathlib import Path

import gguf
import numpy as np

MAGIC = b"BOVPACK1"
RECORD = struct.Struct("<QQf")


def exact(handle, length):
    data = handle.read(length)
    if len(data) != length:
        raise ValueError("Truncated BOVPACK1 stream")
    return data


@contextmanager
def new_output(path):
    handle = open(path, "xb")
    try:
        with handle:
            yield handle
    except BaseException:
        Path(path).unlink(missing_ok=True)
        raise


def pack(source, target):
    reader = gguf.GGUFReader(source)
    with open(source, "rb") as src, new_output(target) as dst:
        dst.write(MAGIC + struct.pack("<I", len(reader.tensors)))
        for t in sorted(reader.tensors, key=lambda t: t.data_offset):
            v = t.data.reshape(-1)
            scale = float(abs(v[0]))
            if v.dtype != np.dtype("<f4") or not np.isfinite(scale) or scale <= 0 or not np.all(abs(v) == scale):
                raise ValueError(f"Expected symmetric nonzero binary F32: {t.name}")
            gap = t.data_offset - src.tell()
            dst.write(RECORD.pack(gap, v.size, scale))
            dst.write(exact(src, gap))
            dst.write(np.packbits(v < 0, bitorder="little").tobytes())
            src.seek(v.nbytes, 1)
        dst.write(src.read())


def unpack(source, target):
    with open(source, "rb") as src, new_output(target) as dst:
        if exact(src, 8) != MAGIC:
            raise ValueError("Unknown format")
        count, = struct.unpack("<I", exact(src, 4))
        for _ in range(count):
            gap, size, scale = RECORD.unpack(exact(src, RECORD.size))
            if size == 0 or not np.isfinite(scale) or scale <= 0:
                raise ValueError("Invalid tensor descriptor")
            dst.write(exact(src, gap))
            bits = exact(src, (size + 7) // 8)
            signs = np.unpackbits(np.frombuffer(bits, np.uint8), count=size, bitorder="little")
            dst.write(np.where(signs, -scale, scale).astype("<f4").tobytes())
        dst.write(src.read())


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=["pack", "unpack"])
    p.add_argument("source", type=Path)
    p.add_argument("target", type=Path)
    args = p.parse_args()
    (pack if args.mode == "pack" else unpack)(args.source, args.target)
