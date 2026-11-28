# Reproduction

In the repository root, run the following using Python 3.11 or later. Both mathematical replays use the standard library.

```sh
python3 -B -I verification/src/submitted.py
python3 -B -I verification/src/replay.py
python3 -B -I scripts/verify_repository.py
```

Expected outputs are in [verification/logs](verification/logs). The first replay uses rational arithmetic on four-site, six-hit histories. The second uses scaled integers, two different cycle sizes and a periodic lift for the boundaries. It also checks deterministic inversion events on deliberately shifted boundary arrays. [Manuscript build](paper/BUILD.md) · [Visualization](visualization/README.md)
