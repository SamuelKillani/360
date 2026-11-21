def common_subsequence(first_part, second_part, third_part):
    first_length = len(first_part)
    second_length = len(second_part)
    third_length = len(third_part)

    length_table = [
        [[0] * (third_length + 1) for _ in range(second_length + 1)]
        for _ in range(first_length + 1)
    ]

    # Find the longest common length for each set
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

    # Walk back to get the common subsequence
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