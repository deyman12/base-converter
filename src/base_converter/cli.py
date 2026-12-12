"""Base Converter CLI."""
import argparse
import base64
import hashlib
import sys

from base_converter._secp import b58check
from base_converter.segwit import (CHARSET, _convertbits,
                                   _hrp_expand, _polymod,
                                   bech32_encode)

B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZ" \
      "abcdefghijkmnopqrstuvwxyz"


def b58decode(text):
    value = 0
    for char in text:
        if char not in B58:
            raise ValueError("not base58")
        value = value * 58 + B58.index(char)
    raw = value.to_bytes((value.bit_length() + 7) // 8,
                         "big")
    return b"\x00" * (len(text) - len(text.lstrip("1"))) + raw


def decode(fmt, text):
    if fmt == "hex":
        return bytes.fromhex(text)
    if fmt == "base64":
        return base64.b64decode(text)
    if fmt == "base58check":
        raw = b58decode(text)
        payload, checksum = raw[:-4], raw[-4:]
        expect = hashlib.sha256(hashlib.sha256(
            payload).digest()).digest()[:4]
        if checksum != expect:
            raise ValueError("base58check checksum "
                             "mismatch")
        return payload
    if fmt == "bech32":
        pos = text.rfind("1")
        hrp, body = text[:pos], text[pos + 1:]
        values = [CHARSET.index(c) for c in body]
        if _polymod(_hrp_expand(hrp) + values) != 1:
            raise ValueError("bech32 checksum mismatch")
        return bytes(_convertbits(values[:-6], 5, 8,
                                  pad=False))
    raise ValueError(fmt)


def encode(fmt, data, hrp="bc"):
    if fmt == "hex":
        return data.hex()
    if fmt == "base64":
        return base64.b64encode(data).decode()
    if fmt == "base58check":
        return b58check(data)
    if fmt == "bech32":
        return bech32_encode(hrp,
                             _convertbits(data, 8, 5))
    raise ValueError(fmt)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="base-converter")
    parser.add_argument("from_format",
                        choices=["hex", "base64",
                                 "base58check", "bech32"])
    parser.add_argument("to_format",
                        choices=["hex", "base64",
                                 "base58check", "bech32"])
    parser.add_argument("value")
    parser.add_argument("--hrp", default="bc")
    args = parser.parse_args(argv)
    try:
        data = decode(args.from_format, args.value)
        print(encode(args.to_format, data, args.hrp))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
