# SPDX-License-Identifier: MIT
import pathlib

# ponytail: one-line BTC call, print verbatim; no fetcher, no config.
p = pathlib.Path(__file__).parent / "entry.txt"
print(p.read_text().strip())
