from collections import Counter


def common_subsequence(first_part, second_part, third_part):
    first_length = len(first_part)
    second_length = len(second_part)
    third_length = len(third_part)

    length_table = [
        [[0] * (third_length + 1) for _ in range(second_length + 1)]
        for _ in range(first_length + 1)
    ]

    # find the longest common length for each set of prefixs
    for first_index in range(1, first_length + 1):
        for second_index in range(1, second_length + 1):
            for third_index in range(1, third_length + 1):
                if (
                    first_part[first_index - 1]
                    == second_part[second_index - 1]
                    == third_part[third_index - 1]
                ):
                    length_table[first_index][second_index][third_index] = (
                        length_table[first_index - 1][second_index - 1][third_index - 1]
                        + 1
                    )
                else:
                    length_table[first_index][second_index][third_index] = max(
                        length_table[first_index - 1][second_index][third_index],
                        length_table[first_index][second_index - 1][third_index],
                        length_table[first_index][second_index][third_index - 1],
                    )

    # move backwards to recover the common subsequence
    common_letters = []
    first_index = first_length
    second_index = second_length
    third_index = third_length

    while first_index > 0 and second_index > 0 and third_index > 0:
        if (
            first_part[first_index - 1]
            == second_part[second_index - 1]
            == third_part[third_index - 1]
        ):
            common_letters.append(first_part[first_index - 1])
            first_index -= 1
            second_index -= 1
            third_index -= 1
        elif (
            length_table[first_index][second_index][third_index]
            == length_table[first_index - 1][second_index][third_index]
        ):
            first_index -= 1
        elif (
            length_table[first_index][second_index][third_index]
            == length_table[first_index][second_index - 1][third_index]
        ):
            second_index -= 1
        else:
            third_index -= 1

    return "".join(reversed(common_letters))


def longest_cubic_subsequence(sequence):
    # new experiment check the whole input is already a longest answer if it is a cube
    sequence_length = len(sequence)
    if sequence_length % 3 == 0:
        block_length = sequence_length // 3
        first_block = sequence[:block_length]
        if sequence == first_block * 3:
            return sequence

    character_counts = Counter(sequence)

    # a character must appear at least three times to be useful
    sequence = "".join(
        character
        for character in sequence
        if character_counts[character] >= 3
    )

    best_block = ""
    sequence_length = len(sequence)

    for first_cut in range(1, sequence_length - 1):
        for second_cut in range(first_cut + 1, sequence_length):
            shortest_part_length = min(
                first_cut,
                second_cut - first_cut,
                sequence_length - second_cut,
            )

            # this split cannot produce a longer block
            if shortest_part_length <= len(best_block):
                continue

            block = common_subsequence(
                sequence[:first_cut],
                sequence[first_cut:second_cut],
                sequence[second_cut:],
            )

            if len(block) > len(best_block):
                best_block = block

    return best_block * 3


if __name__ == "__main__":
    sequence = input("enter a sequence: ")
    result = longest_cubic_subsequence(sequence)

    print("longest cubic subsequence:", result)
    print("length:", len(result))
