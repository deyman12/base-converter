import sys
sys.path.insert(0, "src")
from base_converter.cli import decode, encode


def test_round_trips():
    payload = bytes.fromhex("00a1b2c3d4e5")
    for fmt in ("hex", "base64", "base58check", "bech32"):
        assert decode(fmt, encode(fmt, payload)) == payload
    try:
        decode("base58check",
               encode("base58check", payload)[:-1] + "1")
        assert False
    except ValueError:
        pass


if __name__ == "__main__":
    import traceback
    failed = 0
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            try:
                _fn()
                print(f"PASS {_name}")
            except Exception:
                failed += 1
                traceback.print_exc()
    raise SystemExit(1 if failed else 0)
