# COMP4441 – ComEngPay forensic evidence exchange

Training-only incident disk for the COMP4441 Cyber Security term project. The image contains synthetic data. Work on a copy and verify its SHA-256 before examination.

## Download the exchange package

The 37,811,803-byte archive is stored losslessly in 19 ordered binary parts in `exchange_parts/` because the transfer connector cannot upload the complete archive in a single request.

Clone this repository, or download and extract its source ZIP. From the repository directory, run:

```sh
python3 reconstruct.py
```

This creates `COMP4441_Partner_Exchange.zip` and verifies its exact original size and SHA-256. Do not use an archive that fails verification. Then:

```sh
unzip COMP4441_Partner_Exchange.zip
sha256sum -c staff_exchange.img.sha256
```

Archive contents:
- `staff_exchange.img` – raw ext4 disk, derived partner copy
- `staff_exchange.img.sha256` – checksum
- `PROVENANCE.txt` – redaction and chain-of-custody information

The instructor answer-sheet content was overwritten in place on the derivative; the original disk remains unchanged and is retained separately. The acceptability of this redaction has not been confirmed by the instructor.

Expected image SHA-256: `3bead007d46bf0206ba4fd612376f5ecd8f3e5941ca06f1a843071ea96f18786`

Archive SHA-256: `62a530eba3dc73367911c78e4d84751e5b886ee6a7c055aa34ae5d11be6bd1cd`.
