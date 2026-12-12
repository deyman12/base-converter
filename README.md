# Base Converter

Convert payloads between hex, base64, base58check, and bech32, verifying checksums on the way in.

Standard library only. Offline. No dependencies.

## Install

```bash
pip install git+https://github.com/deyman12/base-converter.git
```

## Usage

```bash
base-converter hex base58check 00a1b2c3...
base-converter bech32 hex bc1q...
base-converter hex bech32 deadbeef --hrp cosmos
```

## Notes

- bech32 here is the raw data encoding without a witness version byte; SegWit addresses add one.

## License

MIT
