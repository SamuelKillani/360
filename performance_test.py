import json
import random
import statistics
import subprocess
import sys
import time
import tracemalloc
from pathlib import Path


TIME_LIMIT = 10
MEMORY_TIMEOUT = 45


def measure_algorithm(algorithm_name, measurement_type, sequence):
    from baseline import longest_cubic_subsequence as baseline_algorithm
    from fasterAlgo import longest_cubic_subsequence as faster_algorithm

    algorithms = {
        "baseline": baseline_algorithm,
        "faster": faster_algorithm,
    }

    algorithm = algorithms[algorithm_name]

    if measurement_type == "time":
        start_time = time.perf_counter()
        result = algorithm(sequence)
        measured_value = time.perf_counter() - start_time
    else:
        tracemalloc.start()

        result = algorithm(sequence)
        used_memory, peak_memory = tracemalloc.get_traced_memory()

        tracemalloc.stop()
        measured_value = peak_memory / 1024

    return measured_value


def run_measurement(algorithm_name, measurement_type, sequence):
    if measurement_type == "time":
        timeout = TIME_LIMIT
    else:
        timeout = MEMORY_TIMEOUT

    try:
        completed_process = subprocess.run(
            [
                sys.executable,
                str(Path(__file__).resolve()),
                "--measure",
                algorithm_name,
                measurement_type,
                sequence,
            ],
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        return None

    if completed_process.returncode != 0:
        raise RuntimeError(completed_process.stderr)

    return json.loads(completed_process.stdout)


def measure_time(algorithm_name, sequence):
    running_times = []

    for repeat in range(3):
        running_time = run_measurement(
            algorithm_name, "time", sequence
        )

        if running_time is None:
            return "Limit"

        running_times.append(running_time)

    middle_time = statistics.median(running_times)

    if middle_time < 0.001:
        return "<0.001"

    return f"{middle_time:.3f}"


def measure_memory(algorithm_name, sequence):
    peak_memory = run_measurement(
        algorithm_name, "memory", sequence
    )

    if peak_memory is None:
        return "Timed out"

    return f"{peak_memory:.1f}"


def make_mixed_input(sequence_length):
    generator = random.Random(360)

    return "".join(
        generator.choice("abcd")
        for position in range(sequence_length)
    )


def make_different_input(sequence_length):
    return "".join(
        chr(0x1000 + position)
        for position in range(sequence_length)
    )


def main():
    timing_cases = [
        ("Different", make_different_input(18)),
        ("Different", make_different_input(24)),
        ("Mixed", make_mixed_input(18)),
        ("Mixed", make_mixed_input(24)),
        ("Cube", "abc" * 24),
        ("Cube", "abc" * 48),
    ]

    print("Running time in seconds")

    for input_type, sequence in timing_cases:
        baseline_time = measure_time("baseline", sequence)
        faster_time = measure_time("faster", sequence)

        print("\nInput:", input_type)
        print("Length:", len(sequence))
        print("Baseline:", baseline_time)
        print("Faster:", faster_time)

    memory_cases = [
        ("Mixed", make_mixed_input(18)),
        ("Cube", "abc" * 48),
    ]

    print("\nExtra memory used (KiB)")

    for input_type, sequence in memory_cases:
        baseline_memory = measure_memory("baseline", sequence)
        faster_memory = measure_memory("faster", sequence)

        print("\nInput:", input_type)
        print("Length:", len(sequence))
        print("Baseline:", baseline_memory)
        print("Faster:", faster_memory)

    print("\nTime limit:", TIME_LIMIT, "seconds")
    print("Limit means the run was stopped.")
  


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--measure":
        print(json.dumps(measure_algorithm(*sys.argv[2:])))
    else:
        main()