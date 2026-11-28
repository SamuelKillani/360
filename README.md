# Longest Cubic Subsequence

This project finds the longest subsequence made of three copies of the same block.

For example, the input abcabcgabc gives abcabcabc, with length 9.

## Requirements

Python 3 is required. No extra packages are needed.

Keep all Python files in the same folder. Open a terminal in that folder.

## Run the algorithms

Run the baseline:

```bash
python baseline.py
```

Run the faster algorithm:

```bash
python fasterAlgo.py
```

When asked, enter a sequence and press Enter. Each program prints the answer and its length.

## Run the correctness tests

```bash
python test_baseline.py
python test_faster.py
```

The tests check known answers. The faster algorithm is also compared with the baseline on every string made from a and b up to length 8.

## Compare running time and memory

```bash
python performance_test.py
```

This prints running times in seconds and extra memory use in KiB.

Each timing run has a 10-second limit. “Limit” means the run was stopped after reaching that limit.

